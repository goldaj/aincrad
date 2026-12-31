"""E12710 – Le pressoir des pommes. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E12710', 'entrance_id': '112710', 'model': 'Rue5', 'sx': '1.173888841', 'sy': '0.963052034', 'sz': '1.139655227', 'shell_width': '19.533510308', 'shell_depth': '11.670069526', 'ground_storey_height': '3.795388067', 'upper_storey_height': '2.995091827', 'storeys': '2', 'door_width': '2.181085466', 'door_height': '2.570385880', 'door_local_x': '0.000000000', 'threshold_x': '1553.262804184', 'threshold_z': '3574.969216309', 'outward_x': '-0.122908673', 'outward_z': '-0.992417986'}
PROFILE={'titre': 'Le pressoir des pommes', 'role': 'jus', 'stock': 'jus', 'display': 'etal', 'apparatus': 'pressoir', 'wood': '65482e', 'warm': 'b3834d', 'accent': '708344', 'secondary': 'd8be6b', 'wall': 'e9d8b4', 'dark': '965d35', 'variant': 17}
CLE='e12710'
SCENE='ServiceE12710'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
