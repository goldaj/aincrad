"""E10711 – L’herbier des chemins. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E10711', 'entrance_id': '110711', 'model': 'Cite9', 'sx': '0.778888913', 'sy': '1.073142529', 'sz': '1.000862082', 'shell_width': '12.960711516', 'shell_depth': '10.248827720', 'ground_storey_height': '4.010333629', 'upper_storey_height': '3.337473264', 'storeys': '3', 'door_width': '1.760288944', 'door_height': '2.942556813', 'door_local_x': '0.000000000', 'threshold_x': '5331.241423187', 'threshold_z': '3259.485303345', 'outward_x': '-0.302203505', 'outward_z': '-0.953243433'}
PROFILE={'titre': 'L’herbier des chemins', 'role': 'herboristerie', 'stock': 'herbes', 'display': 'tiroirs', 'apparatus': 'sechoir', 'wood': '514e30', 'warm': 'b99a61', 'accent': '537b49', 'secondary': 'd7c88e', 'wall': 'e6e3c9', 'dark': '8f5b39', 'variant': 1}
CLE='e10711'
SCENE='ServiceE10711'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
