"""E11646 – Le pot du garde-manger. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E11646', 'entrance_id': '111646', 'model': 'Rue7', 'sx': '0.842222228', 'sy': '0.995438159', 'sz': '0.824137908', 'shell_width': '14.014577874', 'shell_depth': '8.439172173', 'ground_storey_height': '4.095232584', 'upper_storey_height': '3.095812673', 'storeys': '2', 'door_width': '1.564848900', 'door_height': '2.656824445', 'door_local_x': '0.000000000', 'threshold_x': '2336.657130051', 'threshold_z': '3421.282273865', 'outward_x': '0.238702942', 'outward_z': '-0.971092635'}
PROFILE={'titre': 'Le pot du garde-manger', 'role': 'condiments_et_pickles', 'stock': 'pickles', 'display': 'cabinet', 'apparatus': 'seal_counter', 'wood': '624335', 'warm': 'b18b5e', 'accent': '789050', 'secondary': 'd3bc7d', 'wall': 'e6d9bb', 'dark': '8b4d38', 'variant': 31}
CLE='e11646'
SCENE='ServiceE11646'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
