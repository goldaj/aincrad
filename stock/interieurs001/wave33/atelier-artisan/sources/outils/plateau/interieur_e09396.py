"""E09396 — Maison-atelier de finition des étuis à deux bandes de renfort ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E09396', 'entrance_id': '109396', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+11', 'plan_x': '-1435.170000000', 'plan_z': '3264.060000000', 'game_x': '1398.829956055', 'game_y': '0.045759998', 'game_z': '3046.060058594', 'angle_rad': '-0.352381979', 'sx': '0.708888895', 'sy': '1.100978136', 'sz': '1.245689618', 'threshold_x': '1401.031199493', 'threshold_z': '3052.046086426', 'outward_x': '0.345134398', 'outward_z': '0.938553273', 'shell_width': '11.795911210', 'shell_depth': '12.755861693', 'ground_storey_height': '4.114355294', 'upper_storey_height': '3.424042003', 'storeys': '3', 'door_width': '1.602088902', 'door_height': '3.018882049', 'door_local_x': '0.000000000', 'door_local_z': '6.377930846', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=326
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
