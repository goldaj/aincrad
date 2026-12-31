"""E13606 – La table du randonneur. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E13606', 'entrance_id': '113606', 'model': 'Cite3', 'sx': '1.091666650', 'sy': '1.009935975', 'sz': '0.950862078', 'shell_width': '18.165333063', 'shell_depth': '9.736827676', 'ground_storey_height': '3.626680086', 'upper_storey_height': '3.140900882', 'storeys': '3', 'door_width': '2.467166630', 'door_height': '2.769244444', 'door_local_x': '0.000000000', 'threshold_x': '2121.762991638', 'threshold_z': '3718.233055115', 'outward_x': '-0.553972893', 'outward_z': '0.832534704'}
PROFILE={'titre': 'La table du randonneur', 'role': 'auberge', 'stock': 'repas', 'display': 'bar', 'apparatus': 'foyer', 'wood': '69452f', 'warm': 'bb895b', 'accent': '6a7756', 'secondary': 'd7b17c', 'wall': 'efdbb4', 'dark': '8a5033', 'variant': 18}
CLE='e13606'
SCENE='ServiceE13606'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
