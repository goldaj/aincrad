"""E09590 — Atelier des étoiles en tissu ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E09590', 'entrance_id': '109590', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+12', 'plan_x': '-605.000000000', 'plan_z': '3291.510000000', 'game_x': '2229.000000000', 'game_y': '0.010000000', 'game_z': '3073.510009766', 'angle_rad': '0.371057008', 'sx': '1.038333325', 'sy': '1.044927001', 'sz': '1.119827567', 'threshold_x': '2226.921022644', 'threshold_z': '3078.853330078', 'outward_x': '-0.362600707', 'outward_z': '0.931944594', 'shell_width': '17.277866526', 'shell_depth': '11.467034282', 'ground_storey_height': '4.001025487', 'upper_storey_height': '3.249722973', 'storeys': '2', 'door_width': '2.346633314', 'door_height': '2.865189837', 'door_local_x': '0.000000000', 'door_local_z': '5.733517141', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=370
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
