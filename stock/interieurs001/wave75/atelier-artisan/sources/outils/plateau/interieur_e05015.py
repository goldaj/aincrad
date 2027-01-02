"""E05015 — Maison-atelier de montage de petits bancs à deux arcades ouvertes ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E05015', 'entrance_id': '105015', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+09', 'plan_x': '-2166.310000000', 'plan_z': '2536.570000000', 'game_x': '667.690002441', 'game_y': '0.939999998', 'game_z': '2318.570068359', 'angle_rad': '-2.461437855', 'sx': '1.013888877', 'sy': '0.947398663', 'sz': '0.872413805', 'threshold_x': '670.499206848', 'threshold_z': '2315.097273560', 'outward_x': '0.628913384', 'outward_z': '-0.777475373', 'shell_width': '16.871110909', 'shell_depth': '8.933517363', 'ground_storey_height': '3.402108597', 'upper_storey_height': '2.946409841', 'storeys': '3', 'door_width': '2.291388861', 'door_height': '2.597767133', 'door_local_x': '0.000000000', 'door_local_z': '4.466758682', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=68
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
