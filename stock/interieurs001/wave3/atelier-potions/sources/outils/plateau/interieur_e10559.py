"""E10559 – La rosace de chaux. Original ordinary interior, candidate awaiting native QA."""
from pathlib import Path
import sys,os,hashlib,importlib.util,json
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
for name in ('AINCRAD_RECETTES','AINCRAD_BATCH_TOOLS','AINCRAD_COMMERCE_MODULE'):
    if os.getenv(name):sys.path.insert(0,os.environ[name])
sys.path.insert(0,str(ICI/'batch_shared'/'atelier-potions'))
for name,expected in [('interieurs_001_batch_tronc','f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded'),('commerce_v1','11abd51236d3a703610c16be0c38d2c5f69e05c51fc2edadcf576012b49d36b2'),('commerce_v2','36f9ce262430bd639a0ba59d33ef88b9bb7caf32eda0a95a39b8f5adf6c337ed'),('commerce_v3','0db0d20fb71aedc3c907dcfddc2394274d36b43d280cb28133e314d254f69d0a')]:
    spec=importlib.util.find_spec(name)
    if spec is None or spec.origin is None:raise ValueError('Missing pinned batch module '+name)
    actual=hashlib.sha256(Path(spec.origin).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
    if actual!=expected:raise ValueError('Batch module revision mismatch '+name)
import commerce_v3 as C
import interieurs_001_batch_tronc as T
ROW={'origin': 'E10559', 'entrance_id': '110559', 'model': 'Rue3', 'sx': '0.692222206', 'sy': '1.032276750', 'sz': '1.080172418', 'shell_width': '11.518577501', 'shell_depth': '11.060965562', 'ground_storey_height': '3.979426870', 'upper_storey_height': '3.210380691', 'storeys': '3', 'door_width': '1.286148858', 'door_height': '2.755146645', 'door_local_x': '0.000000000', 'threshold_x': '4179.913588867', 'threshold_z': '3240.919606323', 'outward_x': '-0.297708137', 'outward_z': '0.954656936'}
PROFILE={'titre': 'La rosace de chaux', 'role': 'ornements_platre', 'stock': 'plaster', 'display': 'cabinet', 'apparatus': 'pattern', 'wood': '68645b', 'warm': 'ac9879', 'accent': '7e827a', 'secondary': 'dbcab1', 'wall': 'dfd5c2', 'dark': '5c3c2b', 'variant': 97}
CLE='e10559'
SCENE='ServiceE10559'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
