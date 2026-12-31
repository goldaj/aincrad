"""E14997 – La table des parties. Original ordinary interior, candidate awaiting native QA."""
from pathlib import Path
import sys,os,hashlib,importlib.util,json
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
for name in ('AINCRAD_RECETTES','AINCRAD_BATCH_TOOLS','AINCRAD_COMMERCE_MODULE'):
    if os.getenv(name):sys.path.insert(0,os.environ[name])
sys.path.insert(0,str(ICI/'batch_shared'/'atelier-potions'))
for name,expected in [('interieurs_001_batch_tronc','f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded'),('commerce_v1','11abd51236d3a703610c16be0c38d2c5f69e05c51fc2edadcf576012b49d36b2'),('commerce_v2','36f9ce262430bd639a0ba59d33ef88b9bb7caf32eda0a95a39b8f5adf6c337ed'),('commerce_v3','0db0d20fb71aedc3c907dcfddc2394274d36b43d280cb28133e314d254f69d0a')]:
    spec=importlib.util.find_spec(name)
    if spec is None or spec.origin is None:raise ValueError('Missing pinned batch module '+name)
    actual=hashlib.sha256(Path(spec.origin).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
    if actual!=expected:raise ValueError('Batch module revision mismatch '+name)
import commerce_v3 as C
import interieurs_001_batch_tronc as T
ROW={'origin': 'E14997', 'entrance_id': '114997', 'model': 'Rue0', 'sx': '0.911111115', 'sy': '1.002319694', 'sz': '1.120689704', 'shell_width': '15.160888961', 'shell_depth': '11.475862569', 'ground_storey_height': '3.989232380', 'upper_storey_height': '3.117214247', 'storeys': '2', 'door_width': '1.692844453', 'door_height': '2.675191262', 'door_local_x': '0.000000000', 'threshold_x': '1471.126263885', 'threshold_z': '3930.609357910', 'outward_x': '-0.279493865', 'outward_z': '0.960147478'}
PROFILE={'titre': 'La table des parties', 'role': 'jeux_plateau_originaux', 'stock': 'boardgames', 'display': 'bar', 'apparatus': 'pattern', 'wood': '6f4a39', 'warm': 'be945e', 'accent': '77514c', 'secondary': 'dfc68b', 'wall': 'e7d8ba', 'dark': '685040', 'variant': 92}
CLE='e14997'
SCENE='ServiceE14997'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
