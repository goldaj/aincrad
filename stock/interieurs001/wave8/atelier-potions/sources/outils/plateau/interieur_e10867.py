"""E10867 — Les petits rideaux de coffre. Original ordinary interior, recovered author's candidate; native QA pending."""
from pathlib import Path
import sys,os,hashlib,importlib.util,json
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
for name in ('AINCRAD_RECETTES','AINCRAD_BATCH_TOOLS','AINCRAD_COMMERCE_MODULE'):
    if os.getenv(name):sys.path.insert(0,os.environ[name])
sys.path.insert(0,str(ICI/'batch_shared'/'atelier-potions'))
for name,expected in [('commerce_finish_r1', '74508b63f8b21d83032d8b6105c1abf2cbac70657b7373e362b3fe98a98aaa05'), ('commerce_r8', '519aea159988bacd7fa9d3a678e37d1d853fb96a2a96a68caa4de61e0ec310b7'), ('commerce_v1', '11abd51236d3a703610c16be0c38d2c5f69e05c51fc2edadcf576012b49d36b2'), ('commerce_v2', '36f9ce262430bd639a0ba59d33ef88b9bb7caf32eda0a95a39b8f5adf6c337ed'), ('commerce_v3', '0db0d20fb71aedc3c907dcfddc2394274d36b43d280cb28133e314d254f69d0a'), ('commerce_v3_1', '425a3e4e003fd925e3a5802bf068e4cffcc849e686d351f46aa9685dd09ab66d'), ('commerce_v4', '6881f4863f760d3ee595c017fd05c9834e1b9b9fb196e07ee4bbf91e34bc9515'), ('commerce_v5', '1d08b8eba4405400cf82241cd2a743472d0071eccf2b0622357d1da31bf15a10'), ('commerce_v5_1', '6a1915e23944bf1a7c3aa07ca6abf86a05ebfac587ede8502c07ea3287c383e8'), ('commerce_v6', '35cac81ebbdfd683ad3b8c5abb812294a01a8da2fa351ab633f2611cc8b8158b'), ('commerce_v7', '38baeab6db2933a582c1666ab397770eb34bf47aa35c8bfb53781a7024c04c54'), ('interieurs_001_batch_tronc', 'f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded')]:
    spec=importlib.util.find_spec(name)
    if spec is None or spec.origin is None:raise ValueError('Missing pinned batch module '+name)
    actual=hashlib.sha256(Path(spec.origin).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
    if actual!=expected:raise ValueError('Batch module revision mismatch '+name)
import commerce_r8 as C
import interieurs_001_batch_tronc as T
ROW={'origin': 'E10867', 'entrance_id': '110867', 'model': 'Cite7', 'sx': '1.188888864', 'sy': '0.953121960', 'sz': '1.019827608', 'shell_width': '19.783110691', 'shell_depth': '10.443034710', 'ground_storey_height': '3.422660959', 'upper_storey_height': '2.964209296', 'storeys': '3', 'door_width': '2.686888832', 'door_height': '2.613460415', 'door_local_x': '0.000000000', 'threshold_x': '4741.122291260', 'threshold_z': '3296.326471558', 'outward_x': '0.444791533', 'outward_z': '0.895634129'}
PROFILE={'titre': 'Les petits rideaux de coffre', 'role': 'rideaux_etuis', 'stock': 'rideaux_etuis', 'shape': 'holders', 'form': 1, 'display': 'cabinet', 'apparatus': 'binding', 'wood': '685039', 'warm': 'ba956a', 'accent': '758467', 'secondary': 'd9c596', 'wall': 'e7d8ba', 'dark': '685040', 'variant': 368}
CLE='e10867'
SCENE='ServiceE10867'
COMPACT_MEAL=False
def construire(cle=CLE):
    if not COMPACT_MEAL:return C.construire(ROW,PROFILE,cle)
    import commerce_v1 as base
    old=base.meal_local
    def small(m,w,d,h):return old(m,1.18,.68,h)
    base.meal_local=small
    try:return C.construire(ROW,PROFILE,cle)
    finally:base.meal_local=old

def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001';plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
