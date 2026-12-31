"""E06877 — Atelier des boîtes à couvercle étoilé ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E06877', 'entrance_id': '106877', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+10', 'plan_x': '1161.010000000', 'plan_z': '2841.150000000', 'game_x': '3995.010009766', 'game_y': '0.569999993', 'game_z': '2623.149902344', 'angle_rad': '2.971423054', 'sx': '0.733333350', 'sy': '0.971722662', 'sz': '1.093965512', 'threshold_x': '3994.061465683', 'threshold_z': '2617.629700928', 'outward_x': '-0.169349502', 'outward_z': '-0.985556059', 'shell_width': '12.202666950', 'shell_depth': '11.202206845', 'ground_storey_height': '3.917014052', 'upper_storey_height': '3.022057480', 'storeys': '2', 'door_width': '1.657333372', 'door_height': '2.664463540', 'door_local_x': '0.000000000', 'door_local_z': '5.601103423', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=175
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
