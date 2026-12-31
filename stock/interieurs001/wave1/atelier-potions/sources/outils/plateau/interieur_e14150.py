"""E14150 – La vaisselle des saisons. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E14150', 'entrance_id': '114150', 'model': 'Rue3', 'sx': '0.891666646', 'sy': '1.138133168', 'sz': '0.907758606', 'shell_width': '14.837332994', 'shell_depth': '9.295448129', 'ground_storey_height': '4.387503363', 'upper_storey_height': '3.539594153', 'storeys': '3', 'door_width': '1.656716629', 'door_height': '3.037677426', 'door_local_x': '0.000000000', 'threshold_x': '4491.598715363', 'threshold_z': '3802.027614136', 'outward_x': '-0.415487188', 'outward_z': '0.909599031'}
PROFILE={'titre': 'La vaisselle des saisons', 'role': 'vaisselle', 'stock': 'vaisselle', 'display': 'cabinet', 'apparatus': 'balance', 'wood': '4e4e41', 'warm': 'a79677', 'accent': '577e83', 'secondary': 'bce0c7', 'wall': 'e6e1d0', 'dark': '72654a', 'variant': 24}
CLE='e14150'
SCENE='ServiceE14150'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
