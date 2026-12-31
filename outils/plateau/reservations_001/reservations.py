"""Atomic address reservation on a dedicated Git branch. No main modifications.
All producers must adopt this protocol; published branch scan is an additional audit.
Only normal fast-forward pushes; no force, no automatic lease expiry.
"""
import argparse,subprocess,os,json,re,tempfile,time,uuid,pathlib
REF='refs/heads/dot/interieurs001-reservations'; PATH='reservations.json'; SCHEMA='aincrad.reservations/1'; P=pathlib.Path
KEY=re.compile('(?:e[0-9]{5}|[rl][0-9]{4})'); SHA=re.compile('[0-9a-f]{40}'); OWNER=re.compile('[a-z0-9][a-z0-9_-]{1,63}')
class Conflict(ValueError): pass
class Git:
 def __init__(self,repo,remote='origin'): self.repo=P(repo);self.remote=remote
 def run(self,*a,data=None,check=True,env=None):
  p=subprocess.run(['git','-c','gc.auto=0','-c','maintenance.auto=false','-C',str(self.repo),*a],input=data,capture_output=True,env=env)
  if check and p.returncode:raise RuntimeError('git: '+p.stderr.decode(errors='replace').strip())
  return p
 def get(self,*a,**kw): return self.run(*a,**kw).stdout.decode().strip()
 def read(self):
  lines=self.get('ls-remote',self.remote,REF).splitlines()
  if not lines:return None,{'schema':SCHEMA,'entries':{}}
  parent=lines[0].split()[0];self.get('fetch','--no-tags',self.remote,parent)
  d=json.loads(self.get('show',parent+':'+PATH)); validate(d);return parent,d
 def make(self,parent,d):
  validate(d)
  with tempfile.TemporaryDirectory() as t:
   env=dict(os.environ,GIT_INDEX_FILE=str(P(t)/'index'),GIT_AUTHOR_NAME='Aincrad reservations',GIT_AUTHOR_EMAIL='goldaj@users.noreply.github.com',GIT_COMMITTER_NAME='Aincrad reservations',GIT_COMMITTER_EMAIL='goldaj@users.noreply.github.com')
   blob=self.get('hash-object','-w','--stdin',data=(json.dumps(d,sort_keys=True,indent=2)+'\n').encode()); self.get('update-index','--add','--cacheinfo','100644,'+blob+','+PATH,env=env)
   tree=self.get('write-tree',env=env)
   args=['commit-tree',tree]+(['-p',parent] if parent else [])+['-m','Reservation transaction '+uuid.uuid4().hex];return self.get(*args,env=env)
 def publish(self,commit):return self.run('push',self.remote,commit+':'+REF,check=False)
 def audit(self,keys):
  # Conservative scan of branch names containing exact address. Does NOT discover generic branch names.
  lines=self.get('ls-remote','--heads',self.remote).splitlines();hits={k:[] for k in keys}
  for l in lines:
   pin,ref=l.split()
   if ref==REF:continue
   for k in set(re.findall(r'(?<![a-z0-9])(?:e[0-9]{5}|[rl][0-9]{4})(?![a-z0-9])',ref.lower()))&set(keys): hits[k].append({'ref':ref,'pin':pin})
  return hits

def validate(d):
 if d.get('schema')!=SCHEMA or not isinstance(d.get('entries'),dict):raise ValueError('bad schema')
 for k,v in d['entries'].items():
  if not KEY.fullmatch(k) or v['status'] not in ('reserved','candidate','merged','released','known_candidate') or not OWNER.fullmatch(v['owner']) or not isinstance(v['history'],list) or not v['history']:raise ValueError('bad entry')
  if v['status'] in ('candidate','known_candidate','merged') and not SHA.fullmatch(v['pin']):raise ValueError('bad pin')

def apply(d,key,owner,op,pin=None,reason='',known_pins=(),foreign_branches=(),inventory=None):
 if not KEY.fullmatch(key) or not OWNER.fullmatch(owner):raise ValueError('bad key/owner')
 if owner=='unassigned' and op!='seed':raise Conflict('unassigned historical candidate requires coordinator reconciliation')
 if inventory is not None and key not in inventory:raise Conflict('not in inventory')
 e=d['entries'].get(key);state=e['status'] if e else None
 if op=='reserve':
  if state not in (None,'released'):raise Conflict(f'{key} already {state} by {e["owner"]}')
  if known_pins or foreign_branches:raise Conflict('published candidate must be reconciled, not re-reserved')
  status='reserved'
 elif op=='seed':
  if state is not None or not pin or not SHA.fullmatch(pin):raise Conflict('bad initial candidate')
  status='known_candidate'
 else:
  if e is None or e['owner']!=owner:raise Conflict('not owner')
  if state in ('released','merged'):raise Conflict('not active')
  if op=='candidate':status='candidate'
  elif op=='merge':status='merged'
  elif op=='release':
   if state!='reserved' or known_pins or foreign_branches:raise Conflict('published candidate cannot be released without review')
   if not reason.strip():raise Conflict('release requires reason')
   status='released'
  elif op=='heartbeat':status=state;pin=e.get('pin')
  else:raise ValueError('bad action')
  if status in ('candidate','merged','known_candidate') and not SHA.fullmatch(pin or ''):raise ValueError('pin required')
 event={'op':op,'owner':owner,'utc_ns':time.time_ns(),'reason':reason,'nonce':uuid.uuid4().hex}
 if pin:event['pin']=pin
 d['entries'][key]={'owner':owner,'status':status,'pin':pin,'history':(e['history'] if e else [])+[event]};return d

def transaction(g,key,owner,op,pin=None,reason='',inventory=None,known_pins=(),tries=8):
 for _ in range(tries):
  parent,d=g.read()
  if parent is None:raise Conflict('registry disappeared or not initialized: explicit coordinator bootstrap required')
  hits=g.audit({key})[key]
  # For reservation/release all extant pins detected via ref names are conservative blocks.
  apply(d,key,owner,op,pin,reason,known_pins,hits,inventory)
  nonce=d['entries'][key]['history'][-1]['nonce'];c=g.make(parent,d);p=g.publish(c)
  if p.returncode==0:return c
  latest,observed=g.read()
  if latest==c:return c
  if latest and any(h.get('nonce')==nonce and h.get('owner')==owner and h.get('op')==op for h in observed['entries'].get(key,{}).get('history',[])):
   # A later writer advanced the branch after our ambiguous transport result.
   if g.run('merge-base','--is-ancestor',c,latest,check=False).returncode==0:return c
  if latest==parent:raise RuntimeError('push failed without concurrent registry advance: '+p.stderr.decode(errors='replace')[:1000])
 raise Conflict('concurrent updates exhausted retry limit')

def cli():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=P,required=True);p.add_argument('--remote',default='origin');sub=p.add_subparsers(dest='op',required=True)
 sub.add_parser('inspect')
 for name in ('reserve','heartbeat','candidate','merge','release'):
  q=sub.add_parser(name);q.add_argument('key');q.add_argument('--owner',required=True);q.add_argument('--reason',default='');q.add_argument('--pin');q.add_argument('--inventory',type=P);q.add_argument('--blocked-keys',type=P)
 a=p.parse_args();g=Git(a.repo,a.remote)
 if a.op=='inspect':
  parent,d=g.read();print(json.dumps({'registry_pin':parent,'registry':d},indent=2));return
 # First adoption requires root-approved bootstrap; do not allow accidental empty remote state.
 parent,_=g.read()
 if parent is None:raise SystemExit('Registry not initialized: reviewed bootstrap required.')
 # Inventory and exclusions must be supplied and frozen for each reservation.
 if a.op in ('reserve','release') and (not a.inventory or not a.blocked_keys):raise SystemExit('Reserve/release requires inventory and approved exclusions snapshot.')
 def read_keys(p):
  if p is None:return None
  x=json.loads(p.read_bytes());assert isinstance(x,list) and all(KEY.fullmatch(k) for k in x);return set(x)
 inventory=read_keys(a.inventory);known=read_keys(a.blocked_keys) or set();
 print(transaction(g,a.key,a.owner,a.op,pin=a.pin,reason=a.reason,inventory=inventory,known_pins=[a.key] if a.key in known else []))
if __name__=='__main__':cli()
