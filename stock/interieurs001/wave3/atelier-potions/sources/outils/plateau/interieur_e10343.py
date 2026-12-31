"""E10343 – La brosse du quartier. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E10343', 'entrance_id': '110343', 'model': 'Cite3', 'sx': '1.257222209', 'sy': '1.068805218', 'sz': '0.967241412', 'shell_width': '20.920177552', 'shell_depth': '9.904552055', 'ground_storey_height': '3.838079537', 'upper_storey_height': '3.323984227', 'storeys': '3', 'door_width': '2.841322192', 'door_height': '2.930663907', 'door_local_x': '0.000000000', 'threshold_x': '247.805753479', 'threshold_z': '3190.765652466', 'outward_x': '0.544346254', 'outward_z': '-0.838860630'}
PROFILE={'titre': 'La brosse du quartier', 'role': 'brosserie_menage', 'stock': 'brooms', 'display': 'rayonnage', 'apparatus': 'binding', 'wood': '684833', 'warm': 'af8950', 'accent': '728358', 'secondary': 'cfb16d', 'wall': 'dfd5c2', 'dark': '5c3c2b', 'variant': 73}
CLE='e10343'
SCENE='ServiceE10343'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
