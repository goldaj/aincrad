"""E12501 – La marmite du passant. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E12501', 'entrance_id': '112501', 'model': 'Rue6', 'sx': '1.170000048', 'sy': '0.998741567', 'sz': '1.131034425', 'shell_width': '19.468800801', 'shell_depth': '11.581792514', 'ground_storey_height': '3.738289686', 'upper_storey_height': '3.106086274', 'storeys': '3', 'door_width': '2.523690104', 'door_height': '2.665641243', 'door_local_x': '0.000000000', 'threshold_x': '3441.395082855', 'threshold_z': '3556.504447632', 'outward_x': '-0.151088293', 'outward_z': '0.988520272'}
PROFILE={'titre': 'La marmite du passant', 'role': 'rotisserie', 'stock': 'plats', 'display': 'bar', 'apparatus': 'foyer', 'wood': '594332', 'warm': 'b58350', 'accent': 'a35b3d', 'secondary': 'd5a362', 'wall': 'e5d6b7', 'dark': '8d3e2d', 'variant': 14}
CLE='e12501'
SCENE='ServiceE12501'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
