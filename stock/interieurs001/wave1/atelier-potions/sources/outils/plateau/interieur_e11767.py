"""E11767 – La cave aux meules. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E11767', 'entrance_id': '111767', 'model': 'Cite4', 'sx': '1.150000024', 'sy': '1.085569382', 'sz': '0.915517209', 'shell_width': '19.136000404', 'shell_depth': '9.374896225', 'ground_storey_height': '4.156645163', 'upper_storey_height': '3.376120777', 'storeys': '2', 'door_width': '2.599000055', 'door_height': '2.976631245', 'door_local_x': '0.000000000', 'threshold_x': '1991.320616760', 'threshold_z': '3442.120345764', 'outward_x': '0.561216954', 'outward_z': '-0.827668732'}
PROFILE={'titre': 'La cave aux meules', 'role': 'fromager', 'stock': 'fromages', 'display': 'casiers', 'apparatus': 'presse', 'wood': '5a513b', 'warm': 'b79e59', 'accent': '797b45', 'secondary': 'e4c56d', 'wall': 'e9e0be', 'dark': '89753e', 'variant': 10}
CLE='e11767'
SCENE='ServiceE11767'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
