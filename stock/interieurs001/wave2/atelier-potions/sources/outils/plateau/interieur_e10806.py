"""E10806 – Les lentilles du quartier. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E10806', 'entrance_id': '110806', 'model': 'Cite5', 'sx': '1.234999972', 'sy': '1.039339900', 'sz': '1.266379354', 'shell_width': '20.550399538', 'shell_depth': '12.967724581', 'ground_storey_height': '3.884013206', 'upper_storey_height': '3.232347089', 'storeys': '3', 'door_width': '2.791099937', 'door_height': '2.849870006', 'door_local_x': '0.000000000', 'threshold_x': '1794.938707275', 'threshold_z': '3275.669168701', 'outward_x': '-0.139000267', 'outward_z': '-0.990292344'}
PROFILE={'titre': 'Les lentilles du quartier', 'role': 'legumineuses', 'stock': 'pulses', 'display': 'tiroirs', 'apparatus': 'measure_bins', 'wood': '61543a', 'warm': 'b49b72', 'accent': '846e4e', 'secondary': 'd5c695', 'wall': 'e7dec7', 'dark': '766342', 'variant': 34}
CLE='e10806'
SCENE='ServiceE10806'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
