"""E10780 – La mèche et l’huile. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E10780', 'entrance_id': '110780', 'model': 'Rue6', 'sx': '1.378333356', 'sy': '1.053566098', 'sz': '1.105172426', 'shell_width': '22.935467038', 'shell_depth': '11.316965645', 'ground_storey_height': '3.943497906', 'upper_storey_height': '3.276590565', 'storeys': '3', 'door_width': '2.973065048', 'door_height': '2.811967916', 'door_local_x': '0.000000000', 'threshold_x': '3387.705861816', 'threshold_z': '3282.209696960', 'outward_x': '-0.594542138', 'outward_z': '0.804064454'}
PROFILE={'titre': 'La mèche et l’huile', 'role': 'accessoires_de_lampes', 'stock': 'lamp_parts', 'display': 'cabinet', 'apparatus': 'wick_table', 'wood': '644b36', 'warm': 'ba9760', 'accent': '988141', 'secondary': 'efd28e', 'wall': 'e9dfc2', 'dark': '8c6b45', 'variant': 54}
CLE='e10780'
SCENE='ServiceE10780'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
