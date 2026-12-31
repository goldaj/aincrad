"""E13061 – La tasse et le livre. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E13061', 'entrance_id': '113061', 'model': 'Cite0', 'sx': '0.981111134', 'sy': '1.057693481', 'sz': '0.795689676', 'shell_width': '16.325689274', 'shell_depth': '8.147862278', 'ground_storey_height': '4.049908340', 'upper_storey_height': '3.289426727', 'storeys': '2', 'door_width': '2.217311163', 'door_height': '2.900195526', 'door_local_x': '0.000000000', 'threshold_x': '1601.920604973', 'threshold_z': '3631.755623779', 'outward_x': '-0.120136838', 'outward_z': '-0.992757342'}
PROFILE={'titre': 'La tasse et le livre', 'role': 'salle_the', 'stock': 'tasses', 'display': 'cabinet', 'apparatus': 'bouilloire', 'wood': '57433d', 'warm': 'bd9375', 'accent': '667688', 'secondary': 'd7b99b', 'wall': 'e9e0d1', 'dark': '725b6e', 'variant': 16}
CLE='e13061'
SCENE='ServiceE13061'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
