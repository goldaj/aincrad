"""E05637 — Maison-atelier de montage de petits crochets pour ensembles de clefs ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E05637', 'entrance_id': '105637', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+09', 'plan_x': '-681.200000000', 'plan_z': '2635.570000000', 'game_x': '2152.800048828', 'game_y': '0.819999993', 'game_z': '2417.570068359', 'angle_rad': '-2.713463363', 'sx': '0.723333323', 'sy': '1.080211520', 'sz': '0.988793093', 'threshold_x': '2154.901895294', 'threshold_z': '2412.964379578', 'outward_x': '0.415169663', 'outward_z': '-0.909744003', 'shell_width': '12.036266498', 'shell_depth': '10.125241275', 'ground_storey_height': '4.136129911', 'upper_storey_height': '3.359457828', 'storeys': '2', 'door_width': '1.634733310', 'door_height': '2.961939988', 'door_local_x': '0.000000000', 'door_local_z': '5.062620638', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=44
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
