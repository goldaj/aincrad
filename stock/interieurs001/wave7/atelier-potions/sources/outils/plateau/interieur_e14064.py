"""E14064 – La planche à mesurer. Original ordinary interior, candidate awaiting native QA."""
from pathlib import Path
import sys,os,hashlib,importlib.util,json
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
for name in ('AINCRAD_RECETTES','AINCRAD_BATCH_TOOLS','AINCRAD_COMMERCE_MODULE'):
    if os.getenv(name):sys.path.insert(0,os.environ[name])
sys.path.insert(0,str(ICI/'batch_shared'/'atelier-potions'))
for name,expected in [('interieurs_001_batch_tronc','f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded'),('commerce_v1','11abd51236d3a703610c16be0c38d2c5f69e05c51fc2edadcf576012b49d36b2'),('commerce_v2','36f9ce262430bd639a0ba59d33ef88b9bb7caf32eda0a95a39b8f5adf6c337ed'),('commerce_v3','0db0d20fb71aedc3c907dcfddc2394274d36b43d280cb28133e314d254f69d0a'),('commerce_v3_1','425a3e4e003fd925e3a5802bf068e4cffcc849e686d351f46aa9685dd09ab66d'),('commerce_v4','6881f4863f760d3ee595c017fd05c9834e1b9b9fb196e07ee4bbf91e34bc9515'),('commerce_v5','1d08b8eba4405400cf82241cd2a743472d0071eccf2b0622357d1da31bf15a10'),('commerce_v5_1','6a1915e23944bf1a7c3aa07ca6abf86a05ebfac587ede8502c07ea3287c383e8'),('commerce_v6','35cac81ebbdfd683ad3b8c5abb812294a01a8da2fa351ab633f2611cc8b8158b'),('commerce_v7','38baeab6db2933a582c1666ab397770eb34bf47aa35c8bfb53781a7024c04c54')]:
    spec=importlib.util.find_spec(name)
    if spec is None or spec.origin is None:raise ValueError('Missing pinned batch module '+name)
    actual=hashlib.sha256(Path(spec.origin).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
    if actual!=expected:raise ValueError('Batch module revision mismatch '+name)
import commerce_v7 as C
import interieurs_001_batch_tronc as T
ROW={'origin': 'E14064', 'entrance_id': '114064', 'model': 'Cite8', 'sx': '1.091111060', 'sy': '0.990492225', 'sz': '0.948275868', 'shell_width': '18.156088040', 'shell_depth': '9.710344893', 'ground_storey_height': '3.792594728', 'upper_storey_height': '3.080430819', 'storeys': '2', 'door_width': '2.465910996', 'door_height': '2.715929680', 'door_local_x': '0.000000000', 'threshold_x': '3225.508201447', 'threshold_z': '3789.929403381', 'outward_x': '0.187038433', 'outward_z': '0.982352597'}
PROFILE={'titre': 'La planche à mesurer', 'role': 'regles_mesure_bois', 'stock': 'measuring_boards', 'display': 'rayonnage', 'apparatus': 'pattern', 'wood': '574b41', 'warm': 'b29b7a', 'accent': '52747c', 'secondary': 'dbc9aa', 'wall': 'dfd5c2', 'dark': '685040', 'variant': 267}
CLE='e14064'
SCENE='ServiceE14064'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
