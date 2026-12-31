"""E11855 – Le fumoir des collines. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E11855', 'entrance_id': '111855', 'model': 'Cite8', 'sx': '1.248333382', 'sy': '1.054734945', 'sz': '0.845689671', 'shell_width': '20.772267476', 'shell_depth': '8.659862229', 'ground_storey_height': '4.038580106', 'upper_storey_height': '3.280225680', 'storeys': '2', 'door_width': '2.821233443', 'door_height': '2.892083220', 'door_local_x': '0.000000000', 'threshold_x': '421.791519318', 'threshold_z': '3455.651861267', 'outward_x': '-0.549314523', 'outward_z': '-0.835615674'}
PROFILE={'titre': 'Le fumoir des collines', 'role': 'fumaisons', 'stock': 'fumaisons', 'display': 'rayonnage', 'apparatus': 'fumoir', 'wood': '493831', 'warm': '98705b', 'accent': '6f4a42', 'secondary': 'c6a477', 'wall': 'd7c4a8', 'dark': '8c4935', 'variant': 11}
CLE='e11855'
SCENE='ServiceE11855'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
