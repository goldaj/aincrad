"""E09671 — Maison-atelier de montage des petits moulins à quatre pales ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E09671', 'entrance_id': '109671', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+12', 'plan_x': '-1316.830000000', 'plan_z': '3303.150000000', 'game_x': '1517.170043945', 'game_y': '-0.000600000', 'game_z': '3085.149902344', 'angle_rad': '2.808060231', 'sx': '1.333888858', 'sy': '1.114742875', 'sz': '1.124137978', 'threshold_x': '1515.285763855', 'threshold_z': '3079.711495972', 'outward_x': '-0.327382821', 'outward_z': '-0.944891787', 'shell_width': '22.195910590', 'shell_depth': '11.511172890', 'ground_storey_height': '4.003041664', 'upper_storey_height': '3.466850342', 'storeys': '3', 'door_width': '3.014588818', 'door_height': '3.056624964', 'door_local_x': '0.000000000', 'door_local_z': '5.755586445', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=343
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
