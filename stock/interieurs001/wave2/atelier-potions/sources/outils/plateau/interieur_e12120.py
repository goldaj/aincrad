"""E12120 – L’écorce confite. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E12120', 'entrance_id': '112120', 'model': 'Cite0', 'sx': '0.696111095', 'sy': '1.018494487', 'sz': '0.823275866', 'shell_width': '11.583288615', 'shell_depth': '8.430344863', 'ground_storey_height': '3.899815390', 'upper_storey_height': '3.167517854', 'storeys': '2', 'door_width': '1.573211074', 'door_height': '2.792711883', 'door_local_x': '0.000000000', 'threshold_x': '4668.159779472', 'threshold_z': '3500.439939270', 'outward_x': '0.049721376', 'outward_z': '0.998763127'}
PROFILE={'titre': 'L’écorce confite', 'role': 'fruits_confits', 'stock': 'candied', 'display': 'tiroirs', 'apparatus': 'packing', 'wood': '6c4638', 'warm': 'bc8757', 'accent': 'b47048', 'secondary': 'e9c07d', 'wall': 'f0dfc7', 'dark': '955c41', 'variant': 41}
CLE='e12120'
SCENE='ServiceE12120'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
