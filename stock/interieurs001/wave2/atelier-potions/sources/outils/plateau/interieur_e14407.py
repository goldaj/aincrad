"""E14407 – La nappe brodée. Original ordinary interior, candidate awaiting native QA."""
from pathlib import Path
import sys,os,hashlib,importlib.util,json
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
for name in ('AINCRAD_RECETTES','AINCRAD_BATCH_TOOLS','AINCRAD_COMMERCE_MODULE'):
    if os.getenv(name):sys.path.insert(0,os.environ[name])
sys.path.insert(0,str(ICI/'batch_shared'/'atelier-potions'))
for name,expected in [('interieurs_001_batch_tronc','f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded'),('commerce_v1','11abd51236d3a703610c16be0c38d2c5f69e05c51fc2edadcf576012b49d36b2'),('commerce_v2','36f9ce262430bd639a0ba59d33ef88b9bb7caf32eda0a95a39b8f5adf6c337ed')]:
    spec=importlib.util.find_spec(name)
    if spec is None or spec.origin is None:raise ValueError('Missing pinned batch module '+name)
    actual=hashlib.sha256(Path(spec.origin).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
    if actual!=expected:raise ValueError('Batch module revision mismatch '+name)
import commerce_v2 as C
import interieurs_001_batch_tronc as T
ROW={'origin': 'E14407', 'entrance_id': '114407', 'model': 'Cite8', 'sx': '0.880000007', 'sy': '1.025799513', 'sz': '0.949999980', 'shell_width': '14.643200112', 'shell_depth': '9.727999795', 'ground_storey_height': '3.927786335', 'upper_storey_height': '3.190236485', 'storeys': '2', 'door_width': '1.988800015', 'door_height': '2.812742264', 'door_local_x': '0.000000000', 'threshold_x': '1770.890137177', 'threshold_z': '3832.580963135', 'outward_x': '-0.150053033', 'outward_z': '-0.988677949'}
PROFILE={'titre': 'La nappe brodée', 'role': 'linge_de_table', 'stock': 'table_linen', 'display': 'etal', 'apparatus': 'cloth_table', 'wood': '69504b', 'warm': 'b59c8d', 'accent': '9b6584', 'secondary': 'dbc1a5', 'wall': 'eee0d5', 'dark': '8b6663', 'variant': 57}
CLE='e14407'
SCENE='ServiceE14407'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
