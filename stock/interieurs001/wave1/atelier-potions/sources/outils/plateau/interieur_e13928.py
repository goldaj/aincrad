"""E13928 – Les lits de la halle. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E13928', 'entrance_id': '113928', 'model': 'Cite1', 'sx': '1.277777739', 'sy': '1.026847005', 'sz': '0.812931017', 'shell_width': '21.262221583', 'shell_depth': '8.324413610', 'ground_storey_height': '3.837327257', 'upper_storey_height': '3.193494185', 'storeys': '3', 'door_width': '2.887777691', 'door_height': '2.815614487', 'door_local_x': '0.000000000', 'threshold_x': '4730.079333954', 'threshold_z': '3761.031235046', 'outward_x': '-0.041003741', 'outward_z': '-0.999158993'}
PROFILE={'titre': 'Les lits de la halle', 'role': 'hebergement', 'stock': 'linge', 'display': 'cabinet', 'apparatus': 'casier', 'wood': '4d3e37', 'warm': '9c8c79', 'accent': '5b7182', 'secondary': 'c8c4ac', 'wall': 'e2dfd2', 'dark': '59616d', 'variant': 19}
CLE='e13928'
SCENE='ServiceE13928'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
