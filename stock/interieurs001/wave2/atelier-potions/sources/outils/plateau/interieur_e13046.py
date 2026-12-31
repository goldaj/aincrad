"""E13046 – Les gants de voyage. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E13046', 'entrance_id': '113046', 'model': 'Cite3', 'sx': '0.977777770', 'sy': '1.140870810', 'sz': '0.990517227', 'shell_width': '16.270222093', 'shell_depth': '10.142896406', 'ground_storey_height': '4.096867077', 'upper_storey_height': '3.548108218', 'storeys': '3', 'door_width': '2.209777760', 'door_height': '3.128267760', 'door_local_x': '0.000000000', 'threshold_x': '156.956137695', 'threshold_z': '3637.351674500', 'outward_x': '-0.468084064', 'outward_z': '0.883683942'}
PROFILE={'titre': 'Les gants de voyage', 'role': 'gants_et_mitaines', 'stock': 'gloves', 'display': 'cabinet', 'apparatus': 'glove_forms', 'wood': '584339', 'warm': 'b5906e', 'accent': '846b8e', 'secondary': 'd8b7a0', 'wall': 'e9ddd0', 'dark': '815b5c', 'variant': 51}
CLE='e13046'
SCENE='ServiceE13046'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
