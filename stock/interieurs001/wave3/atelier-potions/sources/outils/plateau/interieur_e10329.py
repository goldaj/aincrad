"""E10329 – Les tuiles d’ornement. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E10329', 'entrance_id': '110329', 'model': 'Rue3', 'sx': '0.751666666', 'sy': '0.968444586', 'sz': '0.897413796', 'shell_width': '12.507733320', 'shell_depth': '9.189517270', 'ground_storey_height': '3.733353878', 'upper_storey_height': '3.011862662', 'storeys': '3', 'door_width': '1.396596665', 'door_height': '2.584778600', 'door_local_x': '0.000000000', 'threshold_x': '3177.716813354', 'threshold_z': '3196.463159485', 'outward_x': '-0.544785397', 'outward_z': '0.838575502'}
PROFILE={'titre': 'Les tuiles d’ornement', 'role': 'carreaux_ornementaux', 'stock': 'tiles', 'display': 'bacs', 'apparatus': 'pattern', 'wood': '5e4337', 'warm': 'aa835c', 'accent': '42666e', 'secondary': 'c7ab79', 'wall': 'dfd5c2', 'dark': '685040', 'variant': 75}
CLE='e10329'
SCENE='ServiceE10329'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
