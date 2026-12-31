"""E13054 – Le capuchon des pluies. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E13054', 'entrance_id': '113054', 'model': 'Cite1', 'sx': '1.051111121', 'sy': '1.039778948', 'sz': '1.169827575', 'shell_width': '17.490489051', 'shell_depth': '11.979034371', 'ground_storey_height': '3.885653928', 'upper_storey_height': '3.233712528', 'storeys': '3', 'door_width': '2.375511133', 'door_height': '2.851073875', 'door_local_x': '0.000000000', 'threshold_x': '1050.891759949', 'threshold_z': '3629.121751709', 'outward_x': '-0.570713567', 'outward_z': '-0.821149209'}
PROFILE={'titre': 'Le capuchon des pluies', 'role': 'capuchons_et_coiffes', 'stock': 'hoods', 'display': 'rayonnage', 'apparatus': 'cloak_rack', 'wood': '4e5042', 'warm': '9da07c', 'accent': '647c65', 'secondary': 'c7c394', 'wall': 'e1dfc4', 'dark': '687458', 'variant': 52}
CLE='e13054'
SCENE='ServiceE13054'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
