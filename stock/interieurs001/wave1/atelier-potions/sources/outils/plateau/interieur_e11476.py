"""E11476 – Le panier des récoltes. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E11476', 'entrance_id': '111476', 'model': 'Rue5', 'sx': '0.787222230', 'sy': '1.154807091', 'sz': '0.987931029', 'shell_width': '13.099377913', 'shell_depth': '10.116413735', 'ground_storey_height': '4.551094745', 'upper_storey_height': '3.591450052', 'storeys': '2', 'door_width': '1.462658904', 'door_height': '3.082180125', 'door_local_x': '0.000000000', 'threshold_x': '3178.345332336', 'threshold_z': '3393.304613953', 'outward_x': '0.546686662', 'outward_z': '-0.837337264'}
PROFILE={'titre': 'Le panier des récoltes', 'role': 'primeur', 'stock': 'fruits', 'display': 'bacs', 'apparatus': 'balance', 'wood': '554b2f', 'warm': 'b49d64', 'accent': '577a40', 'secondary': 'd8b15d', 'wall': 'eadfba', 'dark': 'ab4935', 'variant': 12}
CLE='e11476'
SCENE='ServiceE11476'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
