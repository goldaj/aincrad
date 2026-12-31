"""E10077 – La bougie du seuil. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E10077', 'entrance_id': '110077', 'model': 'Rue6', 'sx': '0.740000011', 'sy': '1.043337941', 'sz': '0.953448246', 'shell_width': '12.313600178', 'shell_depth': '9.763310039', 'ground_storey_height': '3.905213914', 'upper_storey_height': '3.244780997', 'storeys': '3', 'door_width': '1.596180023', 'door_height': '2.784668965', 'door_local_x': '0.000000000', 'threshold_x': '1636.429013824', 'threshold_z': '3152.913851013', 'outward_x': '0.360322436', 'outward_z': '0.932827820'}
PROFILE={'titre': 'La bougie du seuil', 'role': 'luminaire', 'stock': 'bougies', 'display': 'vitrine', 'apparatus': 'moulage', 'wood': '5b4339', 'warm': 'c19665', 'accent': 'ba8a42', 'secondary': 'efd399', 'wall': 'f0dfc0', 'dark': '957143', 'variant': 22}
CLE='e10077'
SCENE='ServiceE10077'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
