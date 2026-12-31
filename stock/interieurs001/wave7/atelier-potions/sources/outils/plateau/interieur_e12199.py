"""E12199 – Le panier de monnaie fictive. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E12199', 'entrance_id': '112199', 'model': 'Rue0', 'sx': '1.421666659', 'sy': '0.988415897', 'sz': '1.069827556', 'shell_width': '23.656533206', 'shell_depth': '10.955034171', 'ground_storey_height': '3.933895270', 'upper_storey_height': '3.073973439', 'storeys': '2', 'door_width': '2.641456652', 'door_height': '2.638082029', 'door_local_x': '0.000000000', 'threshold_x': '5489.976040230', 'threshold_z': '3502.081625977', 'outward_x': '-0.102966147', 'outward_z': '-0.994684861'}
PROFILE={'titre': 'Le panier de monnaie fictive', 'role': 'jetons_de_jeu_fictifs', 'stock': 'game_tokens', 'display': 'tiroirs', 'apparatus': 'pattern', 'wood': '74513f', 'warm': 'bfa16f', 'accent': '9a7563', 'secondary': 'dfc5a1', 'wall': 'e7d8ba', 'dark': '534236', 'variant': 268}
CLE='e12199'
SCENE='ServiceE12199'
def construire(cle=CLE):return C.construire(ROW,PROFILE,cle)
def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
