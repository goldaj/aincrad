"""E05401 — Maison-atelier de tournage de petites poignées à double gorge ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E05401', 'entrance_id': '105401', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+17_+09', 'plan_x': '1541.140000000', 'plan_z': '2598.000000000', 'game_x': '4375.140136719', 'game_y': '0.870000005', 'game_z': '2380.000000000', 'angle_rad': '0.269129776', 'sx': '1.271666674', 'sy': '0.988266408', 'sz': '1.065517276', 'threshold_x': '4373.689573212', 'threshold_z': '2385.259066772', 'outward_x': '-0.265892639', 'outward_z': '0.964002647', 'shell_width': '21.160533455', 'shell_depth': '10.910896903', 'ground_storey_height': '3.693151568', 'upper_storey_height': '3.073508530', 'storeys': '3', 'door_width': '2.873966683', 'door_height': '2.709826492', 'door_local_x': '0.000000000', 'door_local_z': '5.455448451', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=88
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
