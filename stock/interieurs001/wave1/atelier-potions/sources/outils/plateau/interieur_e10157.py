"""E10157 – Les fioles d’ambre. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E10157', 'entrance_id': '110157', 'model': 'Cite7', 'sx': '1.403333362', 'sy': '1.012487769', 'sz': '0.965517240', 'shell_width': '23.351467145', 'shell_depth': '9.886896539', 'ground_storey_height': '3.635843579', 'upper_storey_height': '3.148836962', 'storeys': '3', 'door_width': '3.171533398', 'door_height': '2.776241463', 'door_local_x': '0.000000000', 'threshold_x': '4999.443524475', 'threshold_z': '3156.657140503', 'outward_x': '-0.462522492', 'outward_z': '-0.886607548'}
PROFILE={'titre': 'Les fioles d’ambre', 'role': 'apothecaire', 'stock': 'fioles', 'display': 'cabinet', 'apparatus': 'mortier', 'wood': '574a39', 'warm': '9c744b', 'accent': '416b62', 'secondary': 'd2b37a', 'wall': 'e9ddbd', 'dark': '6e4937', 'variant': 0}
CLE='e10157'
SCENE='ServiceE10157'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
