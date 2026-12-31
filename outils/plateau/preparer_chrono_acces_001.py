"""Generate an experimental, opt-in native QA timing copy outside the checkout."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

# Exact one-occurrence anchors fail closed if native bank evolves.
# No await, control, route, setting or capture is removed.
EDITS=(
 ('func _lancer() -> void:\n','func _lancer() -> void:\n\tchrono_001("launch")\n'),
 ('\tjeu=load("res://horunka.tscn").instantiate()\n','\tchrono_001("scene-begin")\n\tjeu=load("res://horunka.tscn").instantiate()\n\tchrono_001("scene-instantiated")\n'),
 ('\troot.add_child(jeu)\n','\troot.add_child(jeu)\n\tchrono_001("scene-added")\n'),
 ('\tawait attendre()\n\tvar filtres:String=','\tawait attendre()\n\tchrono_001("profile-ready")\n\tvar filtres:String='),
 ('\t\tawait etudier(cle,d)\n\t\tif not p.actif(): await autres_portes(d)\n','\t\tchrono_001("visit-begin",cle)\n\t\tawait etudier(cle,d)\n\t\tchrono_001("visit-end",cle)\n\t\tif not p.actif(): await autres_portes(d)\n\t\tchrono_001("other-doors-end",cle)\n'),
 ('\tjeu._fermer(1 if echecs else 0)\n','\tchrono_001("finish")\n\tjeu._fermer(1 if echecs else 0)\n'),
 ('\tfor i in int(args.get("--stabilisation","12")): await process_frame\n\tawait RenderingServer.frame_post_draw\n','\tchrono_001("capture-begin",nom)\n\tfor i in int(args.get("--stabilisation","12")): await process_frame\n\tawait RenderingServer.frame_post_draw\n\tchrono_001("capture-frame",nom)\n'),
 ('\tcontrole(root.get_texture().get_image().save_png(fichier)==OK,"capture "+nom)\n','\tcontrole(root.get_texture().get_image().save_png(fichier)==OK,"capture "+nom)\n\tchrono_001("capture-written",nom)\n'),
)
HELPER='''\n# Experiment only: monotonic clock readings, never used for QA decisions.
func chrono_001(event:String,label:String="-") -> void:
\tif OS.get_cmdline_user_args().has("--chrono-001"):
\t\tprint("CHRONO_001 ",Time.get_ticks_usec()," ",event," ",label)
'''


def require(condition,msg):
    if not condition: raise ValueError(msg)


def transform(src):
    require('chrono_001' not in src,'source already instrumented')
    result=src
    for a,b in EDITS:
        require(result.count(a)==1,'native anchor missing/ambiguous: '+a[:60]);result=result.replace(a,b)
    result+=HELPER
    # Prove byte-identical reversal of every exact insertion.
    inverse=result[:-len(HELPER)]
    for a,b in reversed(EDITS):
        require(inverse.count(b)==1,'reverse anchor ambiguous');inverse=inverse.replace(b,a)
    require(inverse==src,'native byte reversal failed')
    return result


def sha(x):return hashlib.sha256(x).hexdigest()


def prepare(repo,commit,out):
    repo=repo.resolve(strict=True);out=out.resolve()
    require(repo!=out and repo not in out.parents and not out.exists() and re.fullmatch(r'[0-9a-f]{40}',commit),'fresh output outside repository; full pin required')
    def show(n):return subprocess.check_output(['git','-C',str(repo),'show',commit+':'+n])
    src=show('outils/plateau/verifier_acces_001.gd');comp=show('outils/plateau/cadrage_facade_001.gd');dst=transform(src.decode('utf8')).encode('utf8')
    out.mkdir();(out/'verifier_acces_001_chrono.gd').write_bytes(dst);(out/'cadrage_facade_001.gd').write_bytes(comp)
    result={'format':'aincrad.chrono_native_experiment/1','commit':commit,'source_sha256':sha(src),'script_sha256':sha(dst),'companion_sha256':sha(comp),'flag':'--chrono-001','reverse_exact':True,'executed':False,'publication_autorisee':False}
    (out/'plan-chrono.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8');return result


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('repo',type=Path);ap.add_argument('commit');ap.add_argument('out',type=Path);a=ap.parse_args()
    try:print(json.dumps(prepare(a.repo,a.commit,a.out),indent=2));return 0
    except (OSError,ValueError,subprocess.SubprocessError) as exc:print(exc,file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
