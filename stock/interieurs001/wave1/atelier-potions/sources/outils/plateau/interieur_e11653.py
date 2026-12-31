"""E11653 – Le grenier du moulin. Original ordinary interior, candidate awaiting native QA."""
from pathlib import Path
import sys,os,hashlib,importlib.util,json
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
for name in ('AINCRAD_RECETTES','AINCRAD_BATCH_TOOLS','AINCRAD_COMMERCE_MODULE'):
    if os.getenv(name):sys.path.insert(0,os.environ[name])
sys.path.insert(0,str(ICI/'batch_shared'/'atelier-potions'))
for name,expected in [('interieurs_001_batch_tronc','f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded'),('commerce_v1','11abd51236d3a703610c16be0c38d2c5f69e05c51fc2edadcf576012b49d36b2')]:
    spec=importlib.util.find_spec(name)
    if spec is None or spec.origin is None:raise ValueError('Missing pinned batch module '+name)
    actual=hashlib.sha256(Path(spec.origin).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
    if actual!=expected:raise ValueError('Batch module revision mismatch '+name)
import commerce_v1 as C
import interieurs_001_batch_tronc as T
ROW={'origin': 'E11653', 'entrance_id': '111653', 'model': 'Cite10', 'sx': '0.970555550', 'sy': '1.053374171', 'sz': '1.087068941', 'shell_width': '16.150044353', 'shell_depth': '11.131585951', 'ground_storey_height': '4.246151284', 'upper_storey_height': '3.275993673', 'storeys': '2', 'door_width': '2.193455543', 'door_height': '2.888351978', 'door_local_x': '0.000000000', 'threshold_x': '5412.620438995', 'threshold_z': '3431.757906494', 'outward_x': '0.264209719', 'outward_z': '0.964465253'}
PROFILE={'titre': 'Le grenier du moulin', 'role': 'graineterie', 'stock': 'grains', 'display': 'bacs', 'apparatus': 'mesure', 'wood': '6d5537', 'warm': 'bd9d69', 'accent': '8a764a', 'secondary': 'e0cca0', 'wall': 'ede1c5', 'dark': '7d6240', 'variant': 7}
CLE='e11653'
SCENE='ServiceE11653'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
