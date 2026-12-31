"""E12631 – Le panier de voyage. Original ordinary interior, candidate awaiting native QA."""
from pathlib import Path
import sys,os,hashlib,importlib.util,json
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
for name in ('AINCRAD_RECETTES','AINCRAD_BATCH_TOOLS','AINCRAD_COMMERCE_MODULE'):
    if os.getenv(name):sys.path.insert(0,os.environ[name])
sys.path.insert(0,str(ICI/'batch_shared'/'atelier-potions'))
for name,expected in [('interieurs_001_batch_tronc','f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded'),('commerce_v1','11abd51236d3a703610c16be0c38d2c5f69e05c51fc2edadcf576012b49d36b2'),('commerce_v2','36f9ce262430bd639a0ba59d33ef88b9bb7caf32eda0a95a39b8f5adf6c337ed')]:
    spec=importlib.util.find_spec(name)
    if spec is None or spec.origin is None:raise ValueError('Missing pinned batch module '+name)
    actual=hashlib.sha256(Path(spec.origin).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
    if actual!=expected:raise ValueError('Batch module revision mismatch '+name)
import commerce_v2 as C
import interieurs_001_batch_tronc as T
ROW={'origin': 'E12631', 'entrance_id': '112631', 'model': 'Cite11', 'sx': '0.766666666', 'sy': '1.150419712', 'sz': '0.937068990', 'shell_width': '12.757333322', 'shell_depth': '9.595586456', 'ground_storey_height': '4.131157186', 'upper_storey_height': '3.577805305', 'storeys': '3', 'door_width': '1.732666665', 'door_height': '3.154450850', 'door_local_x': '0.000000000', 'threshold_x': '1390.548008270', 'threshold_z': '3565.720415649', 'outward_x': '-0.352658397', 'outward_z': '-0.935752134'}
PROFILE={'titre': 'Le panier de voyage', 'role': 'pique_nique', 'stock': 'picnic', 'display': 'etal', 'apparatus': 'packing', 'wood': '5d5738', 'warm': 'b4a66f', 'accent': '7e8553', 'secondary': 'dcc78d', 'wall': 'e8dfbe', 'dark': '7b7244', 'variant': 66}
CLE='e12631'
SCENE='ServiceE12631'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
