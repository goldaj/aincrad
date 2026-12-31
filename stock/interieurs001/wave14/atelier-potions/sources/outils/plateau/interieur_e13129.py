"""E13129 — Les boîtes à laine tressées. Original ordinary interior, recovered author's candidate; native QA pending."""
from pathlib import Path
import sys,os,hashlib,importlib.util,json
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
for name in ('AINCRAD_RECETTES','AINCRAD_BATCH_TOOLS','AINCRAD_COMMERCE_MODULE'):
    if os.getenv(name):sys.path.insert(0,os.environ[name])
sys.path.insert(0,str(ICI/'batch_shared'/'atelier-potions'))
for name,expected in [('commerce_finish_r1', '74508b63f8b21d83032d8b6105c1abf2cbac70657b7373e362b3fe98a98aaa05'), ('commerce_r13', '45d1215b315a9b8bd073de0bdcbfbf0661f347bafac3862c0eb306aadbfa56d4'), ('commerce_r14', '4c79c1b0f6f4da1acaa8e50c98a3baf5f169ffaa27d6f34ec4f1acea56c84161'), ('commerce_r8', '519aea159988bacd7fa9d3a678e37d1d853fb96a2a96a68caa4de61e0ec310b7'), ('commerce_v1', '11abd51236d3a703610c16be0c38d2c5f69e05c51fc2edadcf576012b49d36b2'), ('commerce_v2', '36f9ce262430bd639a0ba59d33ef88b9bb7caf32eda0a95a39b8f5adf6c337ed'), ('commerce_v3', '0db0d20fb71aedc3c907dcfddc2394274d36b43d280cb28133e314d254f69d0a'), ('commerce_v3_1', '425a3e4e003fd925e3a5802bf068e4cffcc849e686d351f46aa9685dd09ab66d'), ('commerce_v4', '6881f4863f760d3ee595c017fd05c9834e1b9b9fb196e07ee4bbf91e34bc9515'), ('commerce_v5', '1d08b8eba4405400cf82241cd2a743472d0071eccf2b0622357d1da31bf15a10'), ('commerce_v5_1', '6a1915e23944bf1a7c3aa07ca6abf86a05ebfac587ede8502c07ea3287c383e8'), ('commerce_v6', '35cac81ebbdfd683ad3b8c5abb812294a01a8da2fa351ab633f2611cc8b8158b'), ('commerce_v7', '38baeab6db2933a582c1666ab397770eb34bf47aa35c8bfb53781a7024c04c54'), ('interieurs_001_batch_tronc', 'f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded')]:
    spec=importlib.util.find_spec(name)
    if spec is None or spec.origin is None:raise ValueError('Missing pinned batch module '+name)
    actual=hashlib.sha256(Path(spec.origin).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
    if actual!=expected:raise ValueError('Batch module revision mismatch '+name)
import commerce_r14 as C
import interieurs_001_batch_tronc as T
ROW={'origin': 'E13129', 'entrance_id': '113129', 'model': 'Cite4', 'sx': '1.162777744', 'sy': '1.018452644', 'sz': '0.998275842', 'shell_width': '19.348621652', 'shell_depth': '10.222344622', 'ground_storey_height': '3.899655175', 'upper_storey_height': '3.167387724', 'storeys': '2', 'door_width': '2.627877700', 'door_height': '2.792597151', 'door_local_x': '0.000000000', 'threshold_x': '4849.498523026', 'threshold_z': '3650.028268127', 'outward_x': '0.113203218', 'outward_z': '0.993571855'}
PROFILE={'titre': 'Les boîtes à laine tressées', 'role': 'boites_tressees_laine', 'stock': 'boites_tressees_laine', 'shape': 'wovenbottomboxes', 'form': 2, 'display': 'bacs', 'apparatus': 'weaving', 'wood': '634836', 'warm': 'ba9670', 'accent': 'a26740', 'secondary': 'e1c49b', 'wall': 'e9d8bd', 'dark': '625142', 'variant': 597}
CLE='e13129'
SCENE='ServiceE13129'
COMPACT_MEAL=False
PRIVATE_STATION_FALLBACK=False
def construire(cle=CLE):
    import commerce_v1 as base,commerce_finish_r1 as finish
    old=base.meal_local;oldplace=finish._native_placement;legacy=base.make_room_item
    def small(m,w,d,h):return old(m,1.18,.68,h)
    def scoped(d,nom,fn,preferred,y,entries,caption,*,orient=0.,required=True):
        if y<=0:return oldplace(d,nom,fn,preferred,y,entries,caption,orient=orient,required=required)
        def decorated(lot):
            fn(lot)
            if nom=='Rangement1':finish.private_top(lot)
        return legacy(d,nom,decorated,preferred,y,entries,caption,orient=orient,required=required)
    if COMPACT_MEAL:base.meal_local=small
    if PRIVATE_STATION_FALLBACK:finish._native_placement=scoped
    try:return C.construire(ROW,PROFILE,cle)
    finally:base.meal_local=old;finish._native_placement=oldplace

def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001';plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
