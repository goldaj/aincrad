"""E12368 – L’étape du bouillon. Original ordinary interior, candidate awaiting native QA."""
from pathlib import Path
import sys,os,hashlib,importlib.util,json
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
for name in ('AINCRAD_RECETTES','AINCRAD_BATCH_TOOLS','AINCRAD_COMMERCE_MODULE'):
    if os.getenv(name):sys.path.insert(0,os.environ[name])
sys.path.insert(0,str(ICI/'batch_shared'/'atelier-potions'))
for name,expected in [('interieurs_001_batch_tronc','f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded'),('commerce_v1','11abd51236d3a703610c16be0c38d2c5f69e05c51fc2edadcf576012b49d36b2')]:
    spec=importlib.util.find_spec(name)
    if spec is None or spec.origin is None:raise ValueError('Missing pinned batch module '+name)
    actual=hashlib.sha256(Path(spec.origin).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
    if actual!=expected:raise ValueError('Batch module revision mismatch '+name)
import commerce_v1 as C
import interieurs_001_batch_tronc as T
ROW={'origin': 'E12368', 'entrance_id': '112368', 'model': 'Cite11', 'sx': '1.228333385', 'sy': '0.996339977', 'sz': '1.106034518', 'shell_width': '20.439467530', 'shell_depth': '11.325793468', 'ground_storey_height': '3.577856857', 'upper_storey_height': '3.098617328', 'storeys': '3', 'door_width': '2.776033451', 'door_height': '2.731964216', 'door_local_x': '0.000000000', 'threshold_x': '5095.092318268', 'threshold_z': '3537.587896118', 'outward_x': '0.328866640', 'outward_z': '0.944376372'}
PROFILE={'titre': 'L’étape du bouillon', 'role': 'cantine', 'stock': 'soupes', 'display': 'bar', 'apparatus': 'cuivre', 'wood': '4f4940', 'warm': '9c8b65', 'accent': '657b65', 'secondary': 'cab989', 'wall': 'e7dbc0', 'dark': '826c46', 'variant': 15}
CLE='e12368'
SCENE='ServiceE12368'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
