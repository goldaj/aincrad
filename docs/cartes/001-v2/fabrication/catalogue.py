"""Relier les repères aux registres de l'atlas. Hors ligne, Python 3.10+."""
from pathlib import Path
import math
import base64
import struct
import csv
import json
import re
import hashlib
import sys
import io
from collections import Counter
from choix import pour_lecture

DIR = Path(__file__).resolve().parent
V2 = DIR.parent
DOC = V2.parent.parent
ROOT = DOC.parent
OUT = V2 / 'donnees'
OUT.mkdir(exist_ok=True)
ETAT = '8414f43 + AJ01 (D44)'
COMPARAISON = '2f0a9a7'
SENS = {'o': 'Œuvre officielle', 'f': 'Proposition de fans', 'x': 'Extrapolation'}


def lire(path):
    return path.read_text(encoding="utf-8-sig")


def ecrire(path, s):
    path.write_text(s.rstrip() + '\n', encoding='utf-8', newline='\n')


def table(name, num='001', field='etage'):
    items = list(csv.DictReader(io.StringIO(lire(ROOT / "donnees" / (name + ".csv")))))
    return [x for x in items if not field or x[field] == num]


def numeros(s):
    return [int(j) for j in s.split()]


def fix_id(s, values, n=3):
    return [s + str(j).zfill(n) for j in numeros(values)]


def texte(s):
    s = re.sub(r'\[([^\]]+)\]\([^\n)]*\)', r'\1', s)
    return re.sub(r'[*\x60]|<br\s*/?>', '', s).strip()


def ecarts():
    data = {}
    autorise = set(re.findall(r'\[(D\d+) · [^]]+\]\(\.\./docs/divergences\.md', lire(ROOT / 'etages/001.md')))
    blocs = re.split(r'^## (D\d+)\s*\n### ', lire(DOC / "divergences.md"), flags=re.M)
    for k in range(1,len(blocs),2):
        ident, bloc = blocs[k:k+2]
        if ident not in autorise:
            continue
        parties = bloc.split('[Retour au registre]')[0].strip().split('\n\n')
        data[ident] = dict(titre=texte(parties[0]),type=texte(parties[1]).split(' · ')[0],paragraphes=[])
        for ligne in parties[2:]:
            bloc = ligne.split('<br>')
            message = texte(bloc[0])
            if not message or message in ('Incidence sur la carte','Incidence sur le plan'):
                continue
            data[ident]['paragraphes'].append([message, texte(' '.join(bloc[1:])).strip(' ·')])
    return data


def appuis():
    ref = DIR/'ordre-lectures.txt'

    def cle(row):
        return hashlib.sha256(row['repere'].encode('utf-8')).hexdigest()[:16]
    li = table('priorite_jp')
    lookup = {cle(p):p for p in li}
    assert len(lookup)==len(li)
    if '--initialiser' in sys.argv and not ref.exists():
        assert len(li)==147
        ecrire(ref, '\n'.join(cle(r)+' '+r['sources'] for r in li))
    index = [x.split()[0] for x in lire(ref).splitlines() if x.strip()]
    if set(index)!=lookup.keys():
        raise ValueError("Corpus modifié. Rapprocher les passages des repères avant de mettre à jour ordre-lectures.txt")
    return [lookup[k] for k in index]


def zones_v1():
    # Syntaxe de la V1 publiée, sans exécuter son script.
    s = lire(V2.parent/'001-v1'/'zones.js').split('const zones = ')[1].split('];')[0]+']'
    zones = json.loads(re.sub(r',(\s*\])',r'\1',s))
    liens = {1:'hauts-no',2:'hauts-ne',3:'rata',4:'foret',5:'prairie',6:'lac-so',7:'lacs',8:'dalhari',
             9:'vallee',10:'sylve',18:'marais',20:'canyon',21:'montagne'}
    return {ident:zones[k][6] for k,ident in liens.items()}


def alias():
    liens = 'cite prairie place palais eglise horunka rata medai dalhari rezeru tolbana sylve'.split()
    graphies = table('lieux')
    assert [i['lieu'] for i in graphies] == ['Cité du Départ','Champ ouest','Place du portail de la Cité','Palais de Fer Noir','Église du district est 7','Horunka','Plaine de Rata','Medai','Escarpement de Dalhari','Village isolé du livret','Tolbana','Forêt avant la tour']
    return dict(zip(liens,graphies))


def listes():
    lieux = {}
    for ligne in lire(DIR/'reperes.txt').splitlines():
        if not ligne or ligne.startswith('#'):
            continue
        if ligne.startswith('['):
            chapitre = ligne.strip('[]')
            continue
        parts = ligne.split('|')
        assert 12<=len(parts)<=14, ligne
        parts += ['']*(14-len(parts))
        cle, nom, p, se, notes, image, preuves, cotes, litiges, fans, fait, libre, lecture, plan = parts
        genre = {'*':'x','+':'f'}.get(cle[0],'o')
        rep = cle.lstrip('*+')
        assert re.fullmatch('[a-z0-9-]+',rep) and rep not in lieux
        x,y,r,z = map(float,p.split())
        a,b = numeros(notes)
        assert math.hypot(x,y) <= 5000 and 1<=z<=210 and r>0 and libre
        assert (genre!='o' or (fait and preuves)) and (genre!='f' or (fans and lecture))
        assert not fans or lecture,rep
        assert (V2/'vues'/(image[:-1]+'.webp')).is_file() and image[-1] in '0123'
        lieux[rep] = dict(id=rep,titre=nom,chapitre=chapitre,genre=genre,x=x,y=y,r=r,z=z,min=float(se),
                          notes=[a,b],vue=image,preuves=numeros(preuves),cotes=fix_id('C',cotes),
                          ecarts=fix_id('D',litiges,2),fans=fix_id('F',fans),fait=fait,choix=libre,
                          lecture=lecture,plan=plan)
    return lieux


def emprises():
    """Décimales du CSV conservées au centième dans 15 octets par objet."""
    doc = csv.reader(io.StringIO(lire(OUT/'implantations.csv')))
    next(doc)
    tags, octets = {}, bytearray()
    for nom,x,y,w,h,ang,statut in doc:
        assert statut == 'extrapolation'
        nombres = [round(float(valeur)*100) for valeur in (x,y,w,h,ang)]
        octets += struct.pack('<iiHHhB', *nombres, tags.setdefault(nom,len(tags)))
    return dict(types=list(tags), valeurs=base64.b64encode(octets).decode('ascii'))


def fabriquer():
    docs = appuis()
    noms=alias()
    changements=ecarts()
    fans={r['id']:r for r in table('propositions_fans')}
    cotes={r['id']:r for r in table('cotes',field='etage_ou_portee')}
    lieux=listes()
    geog=json.loads(lire(OUT/'traces.json'))
    actifs=set()
    for rec in docs+list(cotes.values())+list(noms.values())+list(fans.values()):
        for champ in ('sources','sources_fans','sources_de_controle'):
            actifs.update(rec.get(champ,'').split())
    sources={x['id']:{k:v for k,v in x.items() if k!='etages_cites_dans_les_observations'} for x in table('sources',field=None) if x['id'] in actifs}
    assert not actifs-sources.keys(), actifs-sources.keys()
    for ident,row in lieux.items():
        assert all(1<=n<=len(docs) for n in row['preuves']), ident
        for classe,tableau in [('ecarts',changements),('cotes',cotes),('fans',fans)]:
            assert set(row[classe])<=tableau.keys(),(ident,set(row[classe])-tableau.keys())
    for ligne in geog['pistes']:
        assert set(ligne['way'])<=lieux.keys()
    for option in geog['options']:
        site=lieux[option['id']]
        assert site['x']==option['x'] and site['y']==option['y']
        assert option['appui'] in site['fans'] or site['genre']=='x'
    signaux=list(csv.DictReader(io.StringIO(lire(OUT/'signaux.csv'))))
    data=dict(ref=ETAT,depuis=COMPARAISON,signaux=signaux,lieux=list(lieux.values()),lectures=docs,sources=sources,noms=noms,
              ecarts=changements,fans=fans,cotes=cotes,teintes=table('ambiances','1'),
              zones=zones_v1(),**{k:geog[k] for k in ('rayon','emprise','pistes','details','riviere','ponts','options','implantations','arbres_hors_villes')})
    data=pour_lecture(data)
    data['interieurs']=json.loads(lire(OUT/'interieurs.json'))['interiors']
    data['emprises']=emprises()
    print('Lecteur',sum(1 for q in data["lectures"] if q),'appuis',len(data["cotes"]),'cotes',len(data["fans"]),'emprunts',len(data["sources"]),'références')
    ecrire(OUT/'atlas.js','// Produit par fabrication/catalogue.py. Lecture locale, sans serveur.\nwindow.ATLAS='+json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+';')

    def serie(path, lignes):
        with open(OUT/path,'w',encoding='utf-8',newline='') as f:
            writer=csv.writer(f,lineterminator='\n')
            writer.writerows(lignes)
    serie('reperes.csv',[['id','nom','secteur','appui_principal','x_est_m','y_sud_m','rayon_indicatif_m','confiance_implantation_pct','confiance_detail_pct','statut_coordonnees','oeuvres','lecteurs','interpretation','lectures','cotes','ecarts','propositions','etude','plan']] +
        [[ident,row['titre'],row['chapitre'],SENS[row['genre']],row['x'],row['y'],row['r'],*row['notes'],'interprétation',row['fait'],row['lecture'],row['choix'],' '.join('L%03d'%k for k in row['preuves']),' '.join(row['cotes']),' '.join(row['ecarts']),' '.join(row['fans']),row['vue'],row['plan']]for ident,row in lieux.items()])
    serie('lectures.csv',[['id',*list(docs[0])]] + [['L%03d'%k,*d.values()] for k,d in enumerate(docs,1)])
    print(len(lieux),'repères',Counter(r['genre'] for r in lieux.values()),len(changements),'écarts',len(docs),'lectures',len(sources),'notices',len(geog['details']),'détails',len(cotes),'cotes')


if __name__ == '__main__':
    fabriquer()
