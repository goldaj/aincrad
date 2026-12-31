"""E12862 – La croûte dorée. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E12862', 'entrance_id': '112862', 'model': 'Rue1', 'sx': '0.840555550', 'sy': '1.092425227', 'sz': '1.205172408', 'shell_width': '13.986844349', 'shell_depth': '12.340965460', 'ground_storey_height': '4.084577924', 'upper_storey_height': '3.397442456', 'storeys': '3', 'door_width': '1.561752212', 'door_height': '2.915682931', 'door_local_x': '0.000000000', 'threshold_x': '3501.564937630', 'threshold_z': '3611.259876099', 'outward_x': '-0.099667085', 'outward_z': '0.995020840'}
PROFILE={'titre': 'La croûte dorée', 'role': 'fournil', 'stock': 'pains', 'display': 'rayonnage', 'apparatus': 'four', 'wood': '6a422c', 'warm': 'b7844e', 'accent': '986443', 'secondary': 'e5c595', 'wall': 'efdabb', 'dark': 'af5637', 'variant': 8}
CLE='e12862'
SCENE='ServiceE12862'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
