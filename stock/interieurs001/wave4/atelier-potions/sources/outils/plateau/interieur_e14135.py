"""E14135 – Le trait au pinceau. Original ordinary interior, candidate awaiting native QA."""
from pathlib import Path
import sys,os,hashlib,importlib.util,json
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
for name in ('AINCRAD_RECETTES','AINCRAD_BATCH_TOOLS','AINCRAD_COMMERCE_MODULE'):
    if os.getenv(name):sys.path.insert(0,os.environ[name])
sys.path.insert(0,str(ICI/'batch_shared'/'atelier-potions'))
for name,expected in [('interieurs_001_batch_tronc','f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded'),('commerce_v1','11abd51236d3a703610c16be0c38d2c5f69e05c51fc2edadcf576012b49d36b2'),('commerce_v2','36f9ce262430bd639a0ba59d33ef88b9bb7caf32eda0a95a39b8f5adf6c337ed'),('commerce_v3','0db0d20fb71aedc3c907dcfddc2394274d36b43d280cb28133e314d254f69d0a'),('commerce_v3_1','425a3e4e003fd925e3a5802bf068e4cffcc849e686d351f46aa9685dd09ab66d'),('commerce_v4','6881f4863f760d3ee595c017fd05c9834e1b9b9fb196e07ee4bbf91e34bc9515')]:
    spec=importlib.util.find_spec(name)
    if spec is None or spec.origin is None:raise ValueError('Missing pinned batch module '+name)
    actual=hashlib.sha256(Path(spec.origin).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
    if actual!=expected:raise ValueError('Batch module revision mismatch '+name)
import commerce_v4 as C
import interieurs_001_batch_tronc as T
ROW={'origin': 'E14135', 'entrance_id': '114135', 'model': 'Rue4', 'sx': '1.202222267', 'sy': '0.989489138', 'sz': '0.856896575', 'shell_width': '20.004978531', 'shell_depth': '8.774620926', 'ground_storey_height': '3.913429541', 'upper_storey_height': '3.077311220', 'storeys': '2', 'door_width': '2.233728973', 'door_height': '2.640946510', 'door_local_x': '0.000000000', 'threshold_x': '769.946682100', 'threshold_z': '3800.365827332', 'outward_x': '-0.025828000', 'outward_z': '0.999666402'}
PROFILE={'titre': 'Le trait au pinceau', 'role': 'pinceaux_d_illustration', 'stock': 'paintbrushes', 'display': 'cabinet', 'apparatus': 'binding', 'wood': '79583c', 'warm': 'c9a575', 'accent': '707c5b', 'secondary': 'e2c79b', 'wall': 'e7d8ba', 'dark': '685040', 'variant': 112}
CLE='e14135'
SCENE='ServiceE14135'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
