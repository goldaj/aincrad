"""E11041 — Les rouleaux de sergé. Original ordinary interior, recovered author's candidate; native QA pending."""
from pathlib import Path
import sys,os,hashlib,importlib.util,json
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
for name in ('AINCRAD_RECETTES','AINCRAD_BATCH_TOOLS','AINCRAD_COMMERCE_MODULE'):
    if os.getenv(name):sys.path.insert(0,os.environ[name])
sys.path.insert(0,str(ICI/'batch_shared'/'atelier-potions'))
for name,expected in [('commerce_finish_r1', '74508b63f8b21d83032d8b6105c1abf2cbac70657b7373e362b3fe98a98aaa05'), ('commerce_r13', '45d1215b315a9b8bd073de0bdcbfbf0661f347bafac3862c0eb306aadbfa56d4'), ('commerce_r14', '4c79c1b0f6f4da1acaa8e50c98a3baf5f169ffaa27d6f34ec4f1acea56c84161'), ('commerce_r15', 'f1c3aa0c352c58d4135634463153b7958ce6d1cbba7b835c9a6b79865c27c38b'), ('commerce_r16', '046143bf67afe138c2474a09d4e03fd0c939cd1e6116a56486143f65296a4350'), ('commerce_r17', 'b88efb26603e53acec4d2da265c95e2e931565c250a21926fc3afe2383bc8603'), ('commerce_r18', 'ee0c84b188e3d12fb0aaa30a789b3c5dcf29d08bbcb7c4bd7452ba3af60b5c93'), ('commerce_r19', '22da33236c2b187131997bf3dc3fa9d819eb87e55897dc1e27b55d1b780ca033'), ('commerce_r8', '519aea159988bacd7fa9d3a678e37d1d853fb96a2a96a68caa4de61e0ec310b7'), ('commerce_v1', '11abd51236d3a703610c16be0c38d2c5f69e05c51fc2edadcf576012b49d36b2'), ('commerce_v2', '36f9ce262430bd639a0ba59d33ef88b9bb7caf32eda0a95a39b8f5adf6c337ed'), ('commerce_v3', '0db0d20fb71aedc3c907dcfddc2394274d36b43d280cb28133e314d254f69d0a'), ('commerce_v3_1', '425a3e4e003fd925e3a5802bf068e4cffcc849e686d351f46aa9685dd09ab66d'), ('commerce_v4', '6881f4863f760d3ee595c017fd05c9834e1b9b9fb196e07ee4bbf91e34bc9515'), ('commerce_v5', '1d08b8eba4405400cf82241cd2a743472d0071eccf2b0622357d1da31bf15a10'), ('commerce_v5_1', '6a1915e23944bf1a7c3aa07ca6abf86a05ebfac587ede8502c07ea3287c383e8'), ('commerce_v6', '35cac81ebbdfd683ad3b8c5abb812294a01a8da2fa351ab633f2611cc8b8158b'), ('commerce_v7', '38baeab6db2933a582c1666ab397770eb34bf47aa35c8bfb53781a7024c04c54'), ('interieurs_001_batch_tronc', 'f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded')]:
    spec=importlib.util.find_spec(name)
    if spec is None or spec.origin is None:raise ValueError('Missing pinned batch module '+name)
    actual=hashlib.sha256(Path(spec.origin).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
    if actual!=expected:raise ValueError('Batch module revision mismatch '+name)
import commerce_r19 as C
import interieurs_001_batch_tronc as T
ROW={'origin': 'E11041', 'entrance_id': '111041', 'model': 'Cite7', 'sx': '0.719444430', 'sy': '1.122428656', 'sz': '0.908620695', 'shell_width': '11.971555311', 'shell_depth': '9.304275918', 'ground_storey_height': '4.030641302', 'upper_storey_height': '3.490753119', 'storeys': '3', 'door_width': '1.625944411', 'door_height': '3.077699374', 'door_local_x': '0.000000000', 'threshold_x': '832.853285065', 'threshold_z': '3328.500463257', 'outward_x': '0.499395308', 'outward_z': '0.866374242'}
PROFILE={'titre': 'Les rouleaux de sergé', 'role': 'rouleaux_serge', 'stock': 'rouleaux_serge', 'shape': 'clothbolts', 'form': 2, 'display': 'rayonnage', 'apparatus': 'sewing', 'wood': '635444', 'warm': 'b0997e', 'accent': '875e4e', 'secondary': 'd4c2b2', 'wall': 'e4ddcd', 'dark': '625649', 'variant': 735}
CLE='e11041'
SCENE='ServiceE11041'
COMPACT_MEAL=True
PRIVATE_STATION_FALLBACK=True
CONNECTED_LAYOUT={'couchage1': (-1.833147941345825, -5.189001844025684), 'repas1': (1.3221879500062628, -4.806001671673932), 'rangement1': (-0.36844443558865864, -5.868144534152824)}
CONNECTED_PLACEMENT={'Couchage1': (-0.3, -0.2), 'Repas1': (0.21, -0.51), 'Rangement1': (-0.19, -0.49)}
def construire(cle=CLE):
    import commerce_v1 as base,commerce_finish_r1 as finish
    old=base.meal_local;oldplace=finish._native_placement;legacy=base.make_room_item;oldpath=base.chemin
    def small(m,w,d,h):return old(m,1.10,.64,h) if CONNECTED_LAYOUT else old(m,1.18,.68,h)
    def scoped(d,nom,fn,preferred,y,entries,caption,*,orient=0.,required=True):
        if y<=0:return oldplace(d,nom,fn,preferred,y,entries,caption,orient=orient,required=required)
        if nom in CONNECTED_PLACEMENT:
            x,z=CONNECTED_PLACEMENT[nom];preferred=(x*base.W,z*base.D)
        def decorated(lot):
            fn(lot)
            if nom=='Rangement1':finish.private_top(lot)
        return legacy(d,nom,decorated,preferred,y,entries,caption,orient=orient,required=required)
    def connected(d,entries,vols):
        adjusted=[]
        for title,key,x,z,y,target in entries:
            if key in CONNECTED_LAYOUT:
                x,z=CONNECTED_LAYOUT[key]
                if not base.free_station(d,x,z,y,.04):raise ValueError("connected station no longer free "+key)
            adjusted.append((title,key,x,z,y,target))
        return oldpath(d,adjusted,vols)
    if CONNECTED_LAYOUT:base.chemin=connected
    if COMPACT_MEAL:base.meal_local=small
    if PRIVATE_STATION_FALLBACK:finish._native_placement=scoped
    try:return C.construire(ROW,PROFILE,cle)
    finally:base.meal_local=old;finish._native_placement=oldplace;base.chemin=oldpath

def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);T.atelier.RECETTES[CLE]=(SCENE,'interieur_'+CLE);T.SCENES[SCENE]='interieurs_001';plan=T.atelier.fabriquer(CLE,sortie)
    f=sortie/'jeu/monde/interieurs_001_additions'/(CLE+'.json');f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
if __name__=='__main__':main()
