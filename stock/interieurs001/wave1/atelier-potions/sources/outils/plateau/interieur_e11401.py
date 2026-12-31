"""E11401 – Le rayon des miels. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E11401', 'entrance_id': '111401', 'model': 'Cite5', 'sx': '0.901666660', 'sy': '1.005217791', 'sz': '0.863793101', 'shell_width': '15.003733216', 'shell_depth': '8.845241354', 'ground_storey_height': '3.756498883', 'upper_storey_height': '3.126227329', 'storeys': '3', 'door_width': '2.037766651', 'door_height': '2.756307182', 'door_local_x': '0.000000000', 'threshold_x': '3068.096302185', 'threshold_z': '3388.495439453', 'outward_x': '-0.597765071', 'outward_z': '0.801671329'}
PROFILE={'titre': 'Le rayon des miels', 'role': 'miellerie', 'stock': 'miel', 'display': 'etal', 'apparatus': 'presse', 'wood': '674b30', 'warm': 'c29348', 'accent': '8c7345', 'secondary': 'e0b56d', 'wall': 'e9dcb4', 'dark': '8b4e29', 'variant': 3}
CLE='e11401'
SCENE='ServiceE11401'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
