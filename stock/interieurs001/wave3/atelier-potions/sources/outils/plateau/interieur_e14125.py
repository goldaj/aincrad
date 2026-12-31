"""E14125 – Le petit tabouret. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E14125', 'entrance_id': '114125', 'model': 'Cite5', 'sx': '0.691111122', 'sy': '0.938325763', 'sz': '1.160344835', 'shell_width': '11.500089071', 'shell_depth': '11.881931108', 'ground_storey_height': '3.506523375', 'upper_storey_height': '2.918193122', 'storeys': '3', 'door_width': '1.561911136', 'door_height': '2.572889241', 'door_local_x': '0.000000000', 'threshold_x': '5438.012659607', 'threshold_z': '3789.267259827', 'outward_x': '0.534057259', 'outward_z': '-0.845448310'}
PROFILE={'titre': 'Le petit tabouret', 'role': 'tabourets_pliables', 'stock': 'mini_stools', 'display': 'etal', 'apparatus': 'workbench', 'wood': '795232', 'warm': 'c29a65', 'accent': '76875c', 'secondary': 'd7b881', 'wall': 'e7d8ba', 'dark': '685040', 'variant': 96}
CLE='e14125'
SCENE='ServiceE14125'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
