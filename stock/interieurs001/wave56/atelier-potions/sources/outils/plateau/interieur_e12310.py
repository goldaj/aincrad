"""E12310 — Cadres de parchemin à cachet. Original ordinary interior, recovered author's candidate; native QA pending."""
from pathlib import Path
import sys,os,hashlib,importlib.util,json
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
for name in ('AINCRAD_RECETTES','AINCRAD_BATCH_TOOLS','AINCRAD_COMMERCE_MODULE'):
    if os.getenv(name):sys.path.insert(0,os.environ[name])
sys.path.insert(0,str(ICI/'batch_shared'/'atelier-potions'))
for name,expected in [('commerce_finish_r1', '74508b63f8b21d83032d8b6105c1abf2cbac70657b7373e362b3fe98a98aaa05'), ('commerce_r13', '45d1215b315a9b8bd073de0bdcbfbf0661f347bafac3862c0eb306aadbfa56d4'), ('commerce_r14', '4c79c1b0f6f4da1acaa8e50c98a3baf5f169ffaa27d6f34ec4f1acea56c84161'), ('commerce_r15', 'f1c3aa0c352c58d4135634463153b7958ce6d1cbba7b835c9a6b79865c27c38b'), ('commerce_r16', '046143bf67afe138c2474a09d4e03fd0c939cd1e6116a56486143f65296a4350'), ('commerce_r17', 'b88efb26603e53acec4d2da265c95e2e931565c250a21926fc3afe2383bc8603'), ('commerce_r18', 'ee0c84b188e3d12fb0aaa30a789b3c5dcf29d08bbcb7c4bd7452ba3af60b5c93'), ('commerce_r19', '22da33236c2b187131997bf3dc3fa9d819eb87e55897dc1e27b55d1b780ca033'), ('commerce_r20', 'ca8d3cf7a48115706cfa4b4a5edd846d2137d58f61a03d9aac7e32c58c7226e4'), ('commerce_r21', '39ace1b67e2e1963884d224aeca24c4f75a3f199be6ae06d69052649a9bfd2cc'), ('commerce_r22', 'a089b87ae899fec376b80a4a0ecd5b1df57902f009025480f07133a64519273a'), ('commerce_r23', '27f3584a2c82e01a0aca0355a4ef7682f9c62ac0a12c3758d35548f74355ea6f'), ('commerce_r24', 'f9fd2b752a40d8ce28bea4684a7d1fdcfa3d6883d4760a15bef6397c55121501'), ('commerce_r25', '46307542eb9e4e2075a63e69f1d6cb08af8a955177d5a7feb0d1a14acd26febb'), ('commerce_r26', '3fcd3ab627fdc948c250883634ecd6019ea43071fed8ca5bd0f8179f5366b10e'), ('commerce_r27', '4521f40a827f1c6ca9da525a1533736dd2670b4d63b293ab3c1ba0831b009002'), ('commerce_r28', '6f8a4b8d91e2fb503accf919450a2b2c41c6a58fd2490c5eae2067640f3367ec'), ('commerce_r28_1', '7241a444f675892dc064ccf9d35491e9c9d12fcb222191959caf46298f9e6a5e'), ('commerce_r29', '854da8c4da12ec2d5392de539d6c630680966a789e4738e31b20242e640ef01c'), ('commerce_r30', '75078837ddb6e684d8df5b2e7ab932ac824046dbf0d7ad8661d23b4680b27d01'), ('commerce_r31', 'c54657c9a15db0b71ebd1d2b2b043ff8b860a3ba2d4fd25e899acc6a86b26169'), ('commerce_r32', 'e09dc106d11683251c72d22f3ccd89836f137cc75658e129f1c54ed2d53f478c'), ('commerce_r33', '3d57c72caa47284cfb10f9f50cd8072164604aca53579c35524bb8ead8b9ee8f'), ('commerce_r34', '0a92a7c37232eca34bc26d9ca895a469445682c1632fafe63e75cb72cf06d8f0'), ('commerce_r35', '093afcd94b5060703c7f9c482f645801a9094328cec8087332c0954a47c64f77'), ('commerce_r36', 'b4ac3e160d2a1633953f60f1f893bd9bbfc5268f5146ef1203691f68e50d1c63'), ('commerce_r37', '5c5001ae270ae87da32b1d6209b1a21ca7b882592af6953d655e3502a222a541'), ('commerce_r38', '92b09d0d886e72a62acd891a30d5f474fd15fc78bef872bd0f21d2b1db73aea6'), ('commerce_r39', '03bcfee7f18175c201a3db8a57bccaa6f3589591e3c3570e6f24cf5b1af49a0c'), ('commerce_r40', '100c93080ea7c4a7dde2608d4d742a469f6aad85228a67e16b4de8081d890f93'), ('commerce_r41', '640afff55ac2ccc770e2cd9f238339e0334ce7bad9f5ac985956dc2f7927f19a'), ('commerce_r42', '8d6355710d2200fc36f0cb6c996e4a41a3466e0ec220274ee49fefaa181c0234'), ('commerce_r43', 'a9e92fb41c12c794d209cf4bb19d47776befa614b364bf36da91cde19120cd5a'), ('commerce_r44', 'e8dbce1b059da0bfaba4e350ee0c0fb8ad4b495c8f752faf12f6b630ef24976d'), ('commerce_r45', '123250ea60b0c3053bd065ea41f6f86cfd6aa862b412b16423c619826db824e6'), ('commerce_r46', 'a4ad69307d9c334252fb2e62f1a5fe1f9fa2819758f845a81c91c283e8d3b4a1'), ('commerce_r47', '1c9782e49f6c97be824d81f7b66056d0353c28231ada4d120d2f67d79026bbc0'), ('commerce_r48', 'bddeceea72fda7059ca9dcbd8432199cbdb967fb0f8f6731f1fd1167dc25e2e4'), ('commerce_r49', 'fc98f274ce06babbee4c159c65e0f15bce2702f613e599c9e3c171aadc9e0182'), ('commerce_r50', '89acd7ddd55bf87e57a6fe5e0905cbbdaad37d86ef38b4b07c6871e2a348900e'), ('commerce_r51', 'f74f86a9eaae0ae914ca0877840024bf423494f812f79fae7c5abbf4eac5a81e'), ('commerce_r52', 'eb4a464e6a75847e47981d53f595008740a53d354ebc2def423196a48e57a9ff'), ('commerce_r53', '07111afc8334c8b8e51a7225d7e8f19a2867ed586f4f646cbaf1f7175398cb7f'), ('commerce_r54', '606e25a7f96526629523ef95a2e104ec3a405ddc0de56308849131dedf918616'), ('commerce_r55', 'eec70375aac99430909c3d8adcf9f67a02d98c1e8daacdc36936792f42121318'), ('commerce_r56', '20e9caba246755392f2584a52e6dc23fe47144390f0128bde61a549b5b03c0f2'), ('commerce_r8', '519aea159988bacd7fa9d3a678e37d1d853fb96a2a96a68caa4de61e0ec310b7'), ('commerce_v1', '11abd51236d3a703610c16be0c38d2c5f69e05c51fc2edadcf576012b49d36b2'), ('commerce_v2', '36f9ce262430bd639a0ba59d33ef88b9bb7caf32eda0a95a39b8f5adf6c337ed'), ('commerce_v3', '0db0d20fb71aedc3c907dcfddc2394274d36b43d280cb28133e314d254f69d0a'), ('commerce_v3_1', '425a3e4e003fd925e3a5802bf068e4cffcc849e686d351f46aa9685dd09ab66d'), ('commerce_v4', '6881f4863f760d3ee595c017fd05c9834e1b9b9fb196e07ee4bbf91e34bc9515'), ('commerce_v5', '1d08b8eba4405400cf82241cd2a743472d0071eccf2b0622357d1da31bf15a10'), ('commerce_v5_1', '6a1915e23944bf1a7c3aa07ca6abf86a05ebfac587ede8502c07ea3287c383e8'), ('commerce_v6', '35cac81ebbdfd683ad3b8c5abb812294a01a8da2fa351ab633f2611cc8b8158b'), ('commerce_v7', '38baeab6db2933a582c1666ab397770eb34bf47aa35c8bfb53781a7024c04c54'), ('interieurs_001_batch_tronc', 'f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded')]:
    spec=importlib.util.find_spec(name)
    if spec is None or spec.origin is None:raise ValueError('Missing pinned batch module '+name)
    actual=hashlib.sha256(Path(spec.origin).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
    if actual!=expected:raise ValueError('Batch module revision mismatch '+name)
import commerce_r56 as C
import interieurs_001_batch_tronc as T
ROW={'origin': 'E12310', 'entrance_id': '112310', 'model': 'Cite5', 'sx': '0.879444468', 'sy': '1.105027199', 'sz': '0.919827573', 'shell_width': '14.633955942', 'shell_depth': '9.419034351', 'ground_storey_height': '4.129486642', 'upper_storey_height': '3.436634588', 'storeys': '3', 'door_width': '1.987544497', 'door_height': '3.029984579', 'door_local_x': '0.000000000', 'threshold_x': '5443.258849869', 'threshold_z': '3519.741059570', 'outward_x': '-0.233784771', 'outward_z': '-0.972288373'}
PROFILE={'titre': 'Cadres de parchemin à cachet', 'role': 'cadres_parchemin_cachet', 'stock': 'cadres_parchemin_cachet', 'shape': 'openparchmentframes', 'form': 0, 'display': 'rich_ladder_back', 'apparatus': 'atelier_etagere_ouverte', 'wood': '635444', 'warm': 'b0997e', 'accent': '875e4e', 'secondary': 'd4c2b2', 'wall': 'e4ddcd', 'dark': '625649', 'variant': 1852}
CLE='e12310'
SCENE='ServiceE12310'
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
