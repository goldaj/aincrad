"""E13998 – Les cadres de voyage. Original ordinary interior, candidate awaiting native QA."""
from pathlib import Path
import sys,os,hashlib,importlib.util,json
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
for name in ('AINCRAD_RECETTES','AINCRAD_BATCH_TOOLS','AINCRAD_COMMERCE_MODULE'):
    if os.getenv(name):sys.path.insert(0,os.environ[name])
sys.path.insert(0,str(ICI/'batch_shared'/'atelier-potions'))
for name,expected in [('interieurs_001_batch_tronc','f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded'),('commerce_v1','11abd51236d3a703610c16be0c38d2c5f69e05c51fc2edadcf576012b49d36b2'),('commerce_v2','36f9ce262430bd639a0ba59d33ef88b9bb7caf32eda0a95a39b8f5adf6c337ed'),('commerce_v3','0db0d20fb71aedc3c907dcfddc2394274d36b43d280cb28133e314d254f69d0a')]:
    spec=importlib.util.find_spec(name)
    if spec is None or spec.origin is None:raise ValueError('Missing pinned batch module '+name)
    actual=hashlib.sha256(Path(spec.origin).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
    if actual!=expected:raise ValueError('Batch module revision mismatch '+name)
import commerce_v3 as C
import interieurs_001_batch_tronc as T
ROW={'origin': 'E13998', 'entrance_id': '113998', 'model': 'Cite7', 'sx': '0.808888871', 'sy': '1.109730840', 'sz': '1.113793114', 'shell_width': '13.459910822', 'shell_depth': '11.405241483', 'ground_storey_height': '3.985043445', 'upper_storey_height': '3.451262912', 'storeys': '3', 'door_width': '1.828088850', 'door_height': '3.042881963', 'door_local_x': '0.000000000', 'threshold_x': '2045.369176331', 'threshold_z': '3780.157648315', 'outward_x': '-0.596364981', 'outward_z': '0.802713404'}
PROFILE={'titre': 'Les cadres de voyage', 'role': 'cadres_photos_fictifs', 'stock': 'frames', 'display': 'rayonnage', 'apparatus': 'pattern', 'wood': '795b41', 'warm': 'c5a774', 'accent': '986a5a', 'secondary': 'e2caa3', 'wall': 'dfd5c2', 'dark': '685040', 'variant': 95}
CLE='e13998'
SCENE='ServiceE13998'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
