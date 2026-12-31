"""E11561 – Le séchoir du rivage. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E11561', 'entrance_id': '111561', 'model': 'Cite2', 'sx': '0.821666691', 'sy': '0.964504361', 'sz': '0.841379324', 'shell_width': '13.672533746', 'shell_depth': '8.615724281', 'ground_storey_height': '3.887917080', 'upper_storey_height': '2.999608563', 'storeys': '2', 'door_width': '1.856966723', 'door_height': '2.644670958', 'door_local_x': '0.000000000', 'threshold_x': '169.025608978', 'threshold_z': '3415.130883484', 'outward_x': '-0.414216736', 'outward_z': '0.910178277'}
PROFILE={'titre': 'Le séchoir du rivage', 'role': 'poissons_seches', 'stock': 'fish_dried', 'display': 'rayonnage', 'apparatus': 'drying_rack', 'wood': '594c40', 'warm': 'ae9272', 'accent': '6f8d83', 'secondary': 'd4c29b', 'wall': 'dedcce', 'dark': '655b4e', 'variant': 38}
CLE='e11561'
SCENE='ServiceE11561'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
