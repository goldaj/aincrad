"""E14629 – Le savon des sources. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E14629', 'entrance_id': '114629', 'model': 'Cite9', 'sx': '1.388888870', 'sy': '1.071434021', 'sz': '0.974137936', 'shell_width': '23.111110797', 'shell_depth': '9.975172462', 'ground_storey_height': '4.003948936', 'upper_storey_height': '3.332159805', 'storeys': '3', 'door_width': '3.138888846', 'door_height': '2.937872086', 'door_local_x': '0.000000000', 'threshold_x': '383.978624725', 'threshold_z': '3874.581017761', 'outward_x': '-0.345134408', 'outward_z': '0.938553270'}
PROFILE={'titre': 'Le savon des sources', 'role': 'savonnerie', 'stock': 'savons', 'display': 'tiroirs', 'apparatus': 'moulage', 'wood': '625343', 'warm': 'b8a88a', 'accent': '74948a', 'secondary': 'e7bf9c', 'wall': 'e7ddcd', 'dark': '987663', 'variant': 25}
CLE='e14629'
SCENE='ServiceE14629'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
