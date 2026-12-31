"""E14809 – Les semis du printemps. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E14809', 'entrance_id': '114809', 'model': 'Cite4', 'sx': '0.864444451', 'sy': '1.033657074', 'sz': '1.021551735', 'shell_width': '14.384355658', 'shell_depth': '10.460689768', 'ground_storey_height': '3.957872936', 'upper_storey_height': '3.214673500', 'storeys': '2', 'door_width': '1.953644458', 'door_height': '2.834287697', 'door_local_x': '0.000000000', 'threshold_x': '4392.077407532', 'threshold_z': '3901.855600281', 'outward_x': '-0.319786264', 'outward_z': '0.947489707'}
PROFILE={'titre': 'Les semis du printemps', 'role': 'pousses_et_semis', 'stock': 'seedlings', 'display': 'bacs', 'apparatus': 'potting_table', 'wood': '55583a', 'warm': 'b09e67', 'accent': '6f9257', 'secondary': 'd8ca93', 'wall': 'e7e2c8', 'dark': '777c48', 'variant': 59}
CLE='e14809'
SCENE='ServiceE14809'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
