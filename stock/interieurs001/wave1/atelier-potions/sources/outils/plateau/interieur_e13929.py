"""E13929 – Les sacs de provision. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E13929', 'entrance_id': '113929', 'model': 'Cite7', 'sx': '1.244999998', 'sy': '1.016361833', 'sz': '0.833620711', 'shell_width': '20.716799960', 'shell_depth': '8.536276080', 'ground_storey_height': '3.649755341', 'upper_storey_height': '3.160885299', 'storeys': '3', 'door_width': '2.813699995', 'door_height': '2.786864145', 'door_local_x': '0.000000000', 'threshold_x': '5521.372941589', 'threshold_z': '3762.054640808', 'outward_x': '0.488012001', 'outward_z': '-0.872836919'}
PROFILE={'titre': 'Les sacs de provision', 'role': 'equipement', 'stock': 'sacs', 'display': 'casiers', 'apparatus': 'casier', 'wood': '584638', 'warm': 'a7835f', 'accent': '526f74', 'secondary': 'd0b185', 'wall': 'e0d1b3', 'dark': '755d47', 'variant': 21}
CLE='e13929'
SCENE='ServiceE13929'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
