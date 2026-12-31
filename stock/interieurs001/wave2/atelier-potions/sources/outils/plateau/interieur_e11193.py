"""E11193 – Les poissons de la rive. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E11193', 'entrance_id': '111193', 'model': 'Cite10', 'sx': '0.815555540', 'sy': '1.020922899', 'sz': '0.999137928', 'shell_width': '13.570844188', 'shell_depth': '10.231172383', 'ground_storey_height': '4.115340207', 'upper_storey_height': '3.175070217', 'storeys': '2', 'door_width': '1.843155521', 'door_height': '2.799370590', 'door_local_x': '0.000000000', 'threshold_x': '5167.003479462', 'threshold_z': '3347.337306519', 'outward_x': '-0.398108744', 'outward_z': '-0.917338230'}
PROFILE={'titre': 'Les poissons de la rive', 'role': 'poissonnerie', 'stock': 'fish', 'display': 'etal', 'apparatus': 'fish_counter', 'wood': '455963', 'warm': 'a4b9af', 'accent': '527883', 'secondary': 'e3d7bd', 'wall': 'd9e3dd', 'dark': '405561', 'variant': 37}
CLE='e11193'
SCENE='ServiceE11193'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
