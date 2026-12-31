"""E10504 – La boîte du novice. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E10504', 'entrance_id': '110504', 'model': 'Rue4', 'sx': '1.377777734', 'sy': '1.071038365', 'sz': '0.981896578', 'shell_width': '22.926221492', 'shell_depth': '10.054620960', 'ground_storey_height': '4.235956735', 'upper_storey_height': '3.330929316', 'storeys': '2', 'door_width': '2.559911030', 'door_height': '2.858601397', 'door_local_x': '0.000000000', 'threshold_x': '1486.813999557', 'threshold_z': '3220.489857483', 'outward_x': '0.223590357', 'outward_z': '-0.974683206'}
PROFILE={'titre': 'La boîte du novice', 'role': 'papeterie', 'stock': 'papier', 'display': 'tiroirs', 'apparatus': 'presse', 'wood': '555043', 'warm': 'ae956b', 'accent': '536d82', 'secondary': 'd0c19a', 'wall': 'e8dfcc', 'dark': '76664d', 'variant': 27}
CLE='e10504'
SCENE='ServiceE10504'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
