"""E14326 – Le fermoir des manteaux. Original ordinary interior, candidate awaiting native QA."""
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
ROW={'origin': 'E14326', 'entrance_id': '114326', 'model': 'Rue6', 'sx': '0.703333336', 'sy': '1.051031351', 'sz': '0.862931055', 'shell_width': '11.703466705', 'shell_depth': '8.836414005', 'ground_storey_height': '3.934010347', 'upper_storey_height': '3.268707502', 'storeys': '3', 'door_width': '1.517090005', 'door_height': '2.805202676', 'door_local_x': '0.000000000', 'threshold_x': '1602.147741089', 'threshold_z': '3827.687752991', 'outward_x': '0.619642060', 'outward_z': '0.784884525'}
PROFILE={'titre': 'Le fermoir des manteaux', 'role': 'fermoirs_bronze_deco', 'stock': 'cloak_clasps', 'display': 'tiroirs', 'apparatus': 'sorting', 'wood': '584b45', 'warm': 'a88e72', 'accent': '7f718d', 'secondary': 'd0bcca', 'wall': 'dfd5c2', 'dark': '685040', 'variant': 186}
CLE='e14326'
SCENE='ServiceE14326'
def construire(cle=CLE):
    # Compact shell: 0.94 × 2.02 m single bed, no clearance or route reduction.
    import commerce_v1 as base
    old=base.bed_local
    def single(m,w,d,h):return old(m,.94,2.02,h)
    base.bed_local=single
    try:return C.construire(ROW,PROFILE,cle)
    finally:base.bed_local=old

def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001'
    plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
