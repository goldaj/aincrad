"""E12203 – Les champignons des bois. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E12203', 'entrance_id': '112203', 'model': 'Cite6', 'sx': '1.243333358', 'sy': '1.101859331', 'sz': '1.087931081', 'shell_width': '20.689067071', 'shell_depth': '11.140414272', 'ground_storey_height': '4.441594964', 'upper_storey_height': '3.426782520', 'storeys': '2', 'door_width': '2.809933388', 'door_height': '3.021298286', 'door_local_x': '0.000000000', 'threshold_x': '3675.553480606', 'threshold_z': '3502.234884644', 'outward_x': '0.226821301', 'outward_z': '-0.973936393'}
PROFILE={'titre': 'Les champignons des bois', 'role': 'champignonnerie', 'stock': 'champignons', 'display': 'etal', 'apparatus': 'sechoir', 'wood': '51433c', 'warm': 'a89173', 'accent': '66586e', 'secondary': 'c5b88a', 'wall': 'e2d9c6', 'dark': '835a47', 'variant': 13}
CLE='e12203'
SCENE='ServiceE12203'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
