"""E05428 — Maison-atelier de montage de petites anses rectangulaires ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E05428', 'entrance_id': '105428', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+09', 'plan_x': '-547.630000000', 'plan_z': '2601.930000000', 'game_x': '2286.370117188', 'game_y': '0.870000005', 'game_z': '2383.929931641', 'angle_rad': '-2.463008642', 'sx': '1.267777764', 'sy': '1.020749688', 'sz': '1.185344814', 'threshold_x': '2290.179554443', 'threshold_z': '2379.205470886', 'outward_x': '0.627691360', 'outward_z': '-0.778462303', 'shell_width': '21.095821994', 'shell_depth': '12.137930899', 'ground_storey_height': '3.814541585', 'upper_storey_height': '3.174531530', 'storeys': '3', 'door_width': '2.865177747', 'door_height': '2.798895645', 'door_local_x': '0.000000000', 'door_local_z': '6.068965449', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=126
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
