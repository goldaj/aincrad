"""E11602 – Le moulin à épices décoratif. Original ordinary interior, candidate awaiting native QA."""
from pathlib import Path
import sys,os,hashlib,importlib.util,json
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
for name in ('AINCRAD_RECETTES','AINCRAD_BATCH_TOOLS','AINCRAD_COMMERCE_MODULE'):
    if os.getenv(name):sys.path.insert(0,os.environ[name])
sys.path.insert(0,str(ICI/'batch_shared'/'atelier-potions'))
for name,expected in [('interieurs_001_batch_tronc','f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded'),('commerce_v1','11abd51236d3a703610c16be0c38d2c5f69e05c51fc2edadcf576012b49d36b2'),('commerce_v2','36f9ce262430bd639a0ba59d33ef88b9bb7caf32eda0a95a39b8f5adf6c337ed'),('commerce_v3','0db0d20fb71aedc3c907dcfddc2394274d36b43d280cb28133e314d254f69d0a'),('commerce_v3_1','425a3e4e003fd925e3a5802bf068e4cffcc849e686d351f46aa9685dd09ab66d'),('commerce_v4','6881f4863f760d3ee595c017fd05c9834e1b9b9fb196e07ee4bbf91e34bc9515'),('commerce_v5','1d08b8eba4405400cf82241cd2a743472d0071eccf2b0622357d1da31bf15a10'),('commerce_v5_1','6a1915e23944bf1a7c3aa07ca6abf86a05ebfac587ede8502c07ea3287c383e8')]:
    spec=importlib.util.find_spec(name)
    if spec is None or spec.origin is None:raise ValueError('Missing pinned batch module '+name)
    actual=hashlib.sha256(Path(spec.origin).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
    if actual!=expected:raise ValueError('Batch module revision mismatch '+name)
import commerce_v5_1 as C
import interieurs_001_batch_tronc as T
ROW={'origin': 'E11602', 'entrance_id': '111602', 'model': 'Cite0', 'sx': '1.363888950', 'sy': '1.000479102', 'sz': '1.156034511', 'shell_width': '22.695112130', 'shell_depth': '11.837793396', 'ground_storey_height': '3.830834482', 'upper_storey_height': '3.111490008', 'storeys': '2', 'door_width': '3.082389027', 'door_height': '2.743313698', 'door_local_x': '0.000000000', 'threshold_x': '105.019809875', 'threshold_z': '3411.852837524', 'outward_x': '0.435859535', 'outward_z': '-0.900014703'}
PROFILE={'titre': 'Le moulin à épices décoratif', 'role': 'moulins_manuels_inertes', 'stock': 'spice_mills', 'display': 'cabinet', 'apparatus': 'turning', 'wood': '6a4b35', 'warm': 'b99063', 'accent': '7f8860', 'secondary': 'd9c596', 'wall': 'e7d8ba', 'dark': '685040', 'variant': 158}
CLE='e11602'
SCENE='ServiceE11602'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
