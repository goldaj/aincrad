"""E10831 – Les épices du voyageur. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E10831', 'entrance_id': '110831', 'model': 'Rue7', 'sx': '1.163888940', 'sy': '1.108273864', 'sz': '0.875862078', 'shell_width': '19.367111959', 'shell_depth': '8.968827677', 'ground_storey_height': '4.559438676', 'upper_storey_height': '3.446731716', 'storeys': '2', 'door_width': '2.162505650', 'door_height': '2.957982942', 'door_local_x': '0.000000000', 'threshold_x': '814.465394745', 'threshold_z': '3283.131705933', 'outward_x': '-0.478232085', 'outward_z': '-0.878233496'}
PROFILE={'titre': 'Les épices du voyageur', 'role': 'epicerie_epices', 'stock': 'epices', 'display': 'tiroirs', 'apparatus': 'balance', 'wood': '694536', 'warm': 'b28652', 'accent': 'b55c37', 'secondary': 'e7c780', 'wall': 'ebd7ba', 'dark': '7a3d32', 'variant': 5}
CLE='e10831'
SCENE='ServiceE10831'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
