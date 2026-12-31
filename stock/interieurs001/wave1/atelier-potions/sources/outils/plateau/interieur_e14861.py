"""E14861 – Les sablés de lune. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E14861', 'entrance_id': '114861', 'model': 'Rue1', 'sx': '0.729999976', 'sy': '0.961995184', 'sz': '1.006034503', 'shell_width': '12.147199607', 'shell_depth': '10.301793311', 'ground_storey_height': '3.596899995', 'upper_storey_height': '2.991805024', 'storeys': '3', 'door_width': '1.356339956', 'door_height': '2.567565147', 'door_local_x': '0.000000000', 'threshold_x': '703.435240707', 'threshold_z': '3898.796577148', 'outward_x': '-0.082460339', 'outward_z': '-0.996594347'}
PROFILE={'titre': 'Les sablés de lune', 'role': 'patisserie', 'stock': 'gateaux', 'display': 'vitrine', 'apparatus': 'moulage', 'wood': '5e433c', 'warm': 'bd8b71', 'accent': 'ad7084', 'secondary': 'ead5ab', 'wall': 'f1e4ce', 'dark': '8c5869', 'variant': 9}
CLE='e14861'
SCENE='ServiceE14861'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
