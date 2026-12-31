"""E11239 – La lacetière. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E11239', 'entrance_id': '111239', 'model': 'Cite11', 'sx': '0.998888891', 'sy': '0.978098035', 'sz': '0.976724109', 'shell_width': '16.621511146', 'shell_depth': '10.001654880', 'ground_storey_height': '3.512350043', 'upper_storey_height': '3.041884888', 'storeys': '3', 'door_width': '2.257488894', 'door_height': '2.681944812', 'door_local_x': '0.000000000', 'threshold_x': '1328.821582794', 'threshold_z': '3364.252478333', 'outward_x': '-0.361624578', 'outward_z': '0.932323798'}
PROFILE={'titre': 'La lacetière', 'role': 'lacets_et_tresses', 'stock': 'laces', 'display': 'tiroirs', 'apparatus': 'weaving', 'wood': '785942', 'warm': 'c4a26b', 'accent': '777d62', 'secondary': 'e0c397', 'wall': 'dfd5c2', 'dark': '5c3c2b', 'variant': 85}
CLE='e11239'
SCENE='ServiceE11239'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
