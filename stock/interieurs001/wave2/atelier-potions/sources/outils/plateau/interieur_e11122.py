"""E11122 – La baratte de la prairie. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E11122', 'entrance_id': '111122', 'model': 'Cite10', 'sx': '1.361111086', 'sy': '0.943617344', 'sz': '0.984482739', 'shell_width': '22.648888463', 'shell_depth': '10.081103244', 'ground_storey_height': '3.803721513', 'upper_storey_height': '2.934649940', 'storeys': '2', 'door_width': '3.076111053', 'door_height': '2.587398757', 'door_local_x': '0.000000000', 'threshold_x': '2258.122293777', 'threshold_z': '3335.613829346', 'outward_x': '0.171069367', 'outward_z': '-0.985258987'}
PROFILE={'titre': 'La baratte de la prairie', 'role': 'cremerie', 'stock': 'dairy', 'display': 'rayonnage', 'apparatus': 'churn', 'wood': '74614a', 'warm': 'c8af83', 'accent': '7790a2', 'secondary': 'e9dcb5', 'wall': 'f0e9d8', 'dark': '958163', 'variant': 36}
CLE='e11122'
SCENE='ServiceE11122'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
