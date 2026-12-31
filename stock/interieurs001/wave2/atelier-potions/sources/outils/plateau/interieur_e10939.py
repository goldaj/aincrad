"""E10939 – Le panier des œufs. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E10939', 'entrance_id': '110939', 'model': 'Cite11', 'sx': '1.318888834', 'sy': '1.100832224', 'sz': '1.042241369', 'shell_width': '21.946310204', 'shell_depth': '10.672551614', 'ground_storey_height': '3.953088516', 'upper_storey_height': '3.423588216', 'storeys': '3', 'door_width': '2.980688766', 'door_height': '3.018481958', 'door_local_x': '0.000000000', 'threshold_x': '3149.059603882', 'threshold_z': '3300.762029419', 'outward_x': '0.532137636', 'outward_z': '-0.846657862'}
PROFILE={'titre': 'Le panier des œufs', 'role': 'oeufs_et_produits_fermiers', 'stock': 'eggs', 'display': 'bacs', 'apparatus': 'egg_stand', 'wood': '665745', 'warm': 'b1a17f', 'accent': '6b8a73', 'secondary': 'e8d4a3', 'wall': 'e9e2ca', 'dark': '7d694c', 'variant': 35}
CLE='e10939'
SCENE='ServiceE10939'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
