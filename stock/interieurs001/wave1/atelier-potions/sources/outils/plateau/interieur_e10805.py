"""E10805 – Le relais des lettres. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E10805', 'entrance_id': '110805', 'model': 'Rue4', 'sx': '0.856111114', 'sy': '1.098171115', 'sz': '0.908620712', 'shell_width': '14.245688930', 'shell_depth': '9.304276091', 'ground_storey_height': '4.343266760', 'upper_storey_height': '3.415312167', 'storeys': '2', 'door_width': '1.590654449', 'door_height': '2.931018706', 'door_local_x': '0.000000000', 'threshold_x': '2552.479197235', 'threshold_z': '3277.370906982', 'outward_x': '-0.492423566', 'outward_z': '-0.870355692'}
PROFILE={'titre': 'Le relais des lettres', 'role': 'courrier', 'stock': 'courrier', 'display': 'tiroirs', 'apparatus': 'balance', 'wood': '574c3a', 'warm': 'b49a65', 'accent': '707b61', 'secondary': 'dac599', 'wall': 'e7dcc1', 'dark': '77523c', 'variant': 20}
CLE='e10805'
SCENE='ServiceE10805'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
