"""E10360 – Les jarres du logis. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E10360', 'entrance_id': '110360', 'model': 'Rue3', 'sx': '1.180555535', 'sy': '1.041373968', 'sz': '1.199999983', 'shell_width': '19.644444105', 'shell_depth': '12.287999825', 'ground_storey_height': '4.014496647', 'upper_storey_height': '3.238673041', 'storeys': '3', 'door_width': '2.193472184', 'door_height': '2.779427121', 'door_local_x': '0.000000000', 'threshold_x': '1107.495360718', 'threshold_z': '3203.326603394', 'outward_x': '0.638902097', 'outward_z': '0.769288054'}
PROFILE={'titre': 'Les jarres du logis', 'role': 'poterie_jarres', 'stock': 'jarres', 'display': 'cabinet', 'apparatus': 'moulage', 'wood': '633c35', 'warm': 'b6875d', 'accent': '8f4658', 'secondary': 'eec280', 'wall': 'e8d8bc', 'dark': '733548', 'variant': 4}
CLE='e10360'
SCENE='ServiceE10360'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
