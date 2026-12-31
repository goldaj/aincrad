"""E14460 – La maille du tamis. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E14460', 'entrance_id': '114460', 'model': 'Rue1', 'sx': '1.282222229', 'sy': '1.012160063', 'sz': '1.076724079', 'shell_width': '21.336177884', 'shell_depth': '11.025654570', 'ground_storey_height': '3.784466475', 'upper_storey_height': '3.147817795', 'storeys': '3', 'door_width': '2.382368901', 'door_height': '2.701455208', 'door_local_x': '0.000000000', 'threshold_x': '831.286252899', 'threshold_z': '3839.372094727', 'outward_x': '-0.073238199', 'outward_z': '-0.997314477'}
PROFILE={'titre': 'La maille du tamis', 'role': 'tamis_et_crible', 'stock': 'sieves', 'display': 'rayonnage', 'apparatus': 'weaving', 'wood': '6b4c39', 'warm': 'b58d57', 'accent': '7d937d', 'secondary': 'd4c686', 'wall': 'e7d8ba', 'dark': '685040', 'variant': 72}
CLE='e14460'
SCENE='ServiceE14460'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
