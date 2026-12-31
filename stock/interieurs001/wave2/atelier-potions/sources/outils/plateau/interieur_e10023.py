"""E10023 – La noisette croquante. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E10023', 'entrance_id': '110023', 'model': 'Cite6', 'sx': '1.229999994', 'sy': '1.005723000', 'sz': '0.832758604', 'shell_width': '20.467199899', 'shell_depth': '8.527448109', 'ground_storey_height': '4.054069411', 'upper_storey_height': '3.127798529', 'storeys': '2', 'door_width': '2.779799986', 'door_height': '2.757692465', 'door_local_x': '0.000000000', 'threshold_x': '3796.591205139', 'threshold_z': '3143.115740662', 'outward_x': '0.572575208', 'outward_z': '0.819852201'}
PROFILE={'titre': 'La noisette croquante', 'role': 'noix_et_graines_grillees', 'stock': 'nuts', 'display': 'etal', 'apparatus': 'roasting', 'wood': '775132', 'warm': 'c09a5a', 'accent': '927440', 'secondary': 'ecce86', 'wall': 'eadbc1', 'dark': '8f5e33', 'variant': 33}
CLE='e10023'
SCENE='ServiceE10023'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
