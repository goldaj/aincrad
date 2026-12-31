"""E10983 – Le sceau de cire. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E10983', 'entrance_id': '110983', 'model': 'Rue4', 'sx': '1.034999954', 'sy': '0.965486765', 'sz': '1.164655201', 'shell_width': '17.222399234', 'shell_depth': '11.926069254', 'ground_storey_height': '3.818500155', 'upper_storey_height': '3.002663839', 'storeys': '2', 'door_width': '1.923029914', 'door_height': '2.576884176', 'door_local_x': '0.000000000', 'threshold_x': '2909.129139175', 'threshold_z': '3308.566634521', 'outward_x': '0.056867041', 'outward_z': '-0.998381760'}
PROFILE={'titre': 'Le sceau de cire', 'role': 'cachets_cire_decoratifs', 'stock': 'seals', 'display': 'tiroirs', 'apparatus': 'pattern', 'wood': '663e35', 'warm': 'b8815b', 'accent': '8e4141', 'secondary': 'd5b66d', 'wall': 'e7d8ba', 'dark': '685040', 'variant': 78}
CLE='e10983'
SCENE='ServiceE10983'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
