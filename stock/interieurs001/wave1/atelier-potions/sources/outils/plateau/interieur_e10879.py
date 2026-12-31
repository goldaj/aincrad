"""E10879 – Le comptoir des infusions. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E10879', 'entrance_id': '110879', 'model': 'Rue7', 'sx': '1.097222210', 'sy': '1.043788910', 'sz': '1.225862037', 'shell_width': '18.257777568', 'shell_depth': '12.552827255', 'ground_storey_height': '4.294147575', 'upper_storey_height': '3.246183510', 'storeys': '2', 'door_width': '2.038638865', 'door_height': '2.785872601', 'door_local_x': '0.000000000', 'threshold_x': '242.727556763', 'threshold_z': '3300.124048462', 'outward_x': '-0.486335374', 'outward_z': '0.873772227'}
PROFILE={'titre': 'Le comptoir des infusions', 'role': 'salon_infusions', 'stock': 'the', 'display': 'bar', 'apparatus': 'bouilloire', 'wood': '55433a', 'warm': 'ad785b', 'accent': '6e566d', 'secondary': 'd0ab84', 'wall': 'f1debe', 'dark': 'a87955', 'variant': 2}
CLE='e10879'
SCENE='ServiceE10879'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
