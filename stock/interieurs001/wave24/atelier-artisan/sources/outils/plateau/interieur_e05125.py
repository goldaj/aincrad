"""E05125 — Maison-atelier de tournage des bobines à double gorge ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E05125', 'entrance_id': '105125', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+09', 'plan_x': '1363.980000000', 'plan_z': '2553.930000000', 'game_x': '4197.979980469', 'game_y': '0.926279962', 'game_z': '2335.929931641', 'angle_rad': '-0.176801851', 'sx': '0.765000000', 'sy': '1.036512971', 'sz': '0.945689628', 'threshold_x': '4198.831589890', 'threshold_z': '2340.696382751', 'outward_x': '0.175882184', 'outward_z': '0.984411224', 'shell_width': '12.729600005', 'shell_depth': '9.683861791', 'ground_storey_height': '4.178183786', 'upper_storey_height': '3.223555340', 'storeys': '2', 'door_width': '1.728900001', 'door_height': '2.842118566', 'door_local_x': '0.000000000', 'door_local_z': '4.841930896', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=92
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
