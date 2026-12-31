"""E13992 – Le marché des étoffes. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E13992', 'entrance_id': '113992', 'model': 'Rue2', 'sx': '1.340000005', 'sy': '1.122521400', 'sz': '1.005172397', 'shell_width': '22.297600085', 'shell_depth': '10.292965346', 'ground_storey_height': '4.290276793', 'upper_storey_height': '3.491041555', 'storeys': '2', 'door_width': '2.489720009', 'door_height': '2.996009618', 'door_local_x': '0.000000000', 'threshold_x': '4318.590565491', 'threshold_z': '3770.443250427', 'outward_x': '0.367313022', 'outward_z': '-0.930097384'}
PROFILE={'titre': 'Le marché des étoffes', 'role': 'draperie', 'stock': 'tissus', 'display': 'etal', 'apparatus': 'mesure', 'wood': '604437', 'warm': 'ab835d', 'accent': '658070', 'secondary': 'd9b1a3', 'wall': 'e9d7bd', 'dark': '9c6258', 'variant': 28}
CLE='e13992'
SCENE='ServiceE13992'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
