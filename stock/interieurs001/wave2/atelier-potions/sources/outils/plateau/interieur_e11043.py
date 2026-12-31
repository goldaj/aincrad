"""E11043 – La tasse recollée. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E11043', 'entrance_id': '111043', 'model': 'Rue3', 'sx': '0.943888859', 'sy': '1.030661225', 'sz': '1.052586220', 'shell_width': '15.706310609', 'shell_depth': '10.778482895', 'ground_storey_height': '3.973199024', 'upper_storey_height': '3.205356411', 'storeys': '3', 'door_width': '1.753745499', 'door_height': '2.750834810', 'door_local_x': '0.000000000', 'threshold_x': '4334.053260803', 'threshold_z': '3321.120997009', 'outward_x': '0.642653891', 'outward_z': '-0.766156627'}
PROFILE={'titre': 'La tasse recollée', 'role': 'vaisselle_reparation_decorative', 'stock': 'ceramic_parts', 'display': 'tiroirs', 'apparatus': 'repair_counter', 'wood': '5a5145', 'warm': 'b29b82', 'accent': '779298', 'secondary': 'e2c7af', 'wall': 'e6e2d5', 'dark': '7d6a5a', 'variant': 53}
CLE='e11043'
SCENE='ServiceE11043'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
