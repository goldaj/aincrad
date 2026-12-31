"""E12364 – Les rubans du matin. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E12364', 'entrance_id': '112364', 'model': 'Rue2', 'sx': '0.869444436', 'sy': '1.216909766', 'sz': '0.899999975', 'shell_width': '14.467555416', 'shell_depth': '9.215999739', 'ground_storey_height': '4.651029126', 'upper_storey_height': '3.784589373', 'storeys': '2', 'door_width': '1.615427762', 'door_height': '3.247932166', 'door_local_x': '0.000000000', 'threshold_x': '2066.629201050', 'threshold_z': '3535.487426453', 'outward_x': '-0.560060775', 'outward_z': '0.828451524'}
PROFILE={'titre': 'Les rubans du matin', 'role': 'mercerie', 'stock': 'rubans', 'display': 'rayonnage', 'apparatus': 'casier', 'wood': '594342', 'warm': 'b28a79', 'accent': '936a8b', 'secondary': 'dfb681', 'wall': 'e8d8c6', 'dark': '875c56', 'variant': 26}
CLE='e12364'
SCENE='ServiceE12364'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
