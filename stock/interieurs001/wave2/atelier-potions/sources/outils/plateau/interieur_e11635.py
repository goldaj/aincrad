"""E11635 – Les verres de rosée. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E11635', 'entrance_id': '111635', 'model': 'Rue6', 'sx': '0.725555582', 'sy': '1.000184655', 'sz': '1.115517221', 'shell_width': '12.073244878', 'shell_depth': '11.422896343', 'ground_storey_height': '3.743691164', 'upper_storey_height': '3.110574278', 'storeys': '3', 'door_width': '1.565023390', 'door_height': '2.669492845', 'door_local_x': '0.000000000', 'threshold_x': '5431.077112579', 'threshold_z': '3427.174782715', 'outward_x': '0.284851963', 'outward_z': '0.958571520'}
PROFILE={'titre': 'Les verres de rosée', 'role': 'verrerie_de_table', 'stock': 'glasses', 'display': 'vitrine', 'apparatus': 'glass_display', 'wood': '526568', 'warm': 'acc1af', 'accent': '6e9a98', 'secondary': 'dae3c6', 'wall': 'e4eae1', 'dark': '59746f', 'variant': 56}
CLE='e11635'
SCENE='ServiceE11635'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
