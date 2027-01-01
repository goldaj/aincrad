"""E09613 — Maison-atelier de montage des plateaux de repas avec bol et coupe haute ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E09613', 'entrance_id': '109613', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+12', 'plan_x': '983.330000000', 'plan_z': '3294.960000000', 'game_x': '3817.330078125', 'game_y': '0.002160000', 'game_z': '3076.959960938', 'angle_rad': '-0.521853432', 'sx': '1.413333381', 'sy': '0.968042791', 'sz': '0.839655202', 'threshold_x': '3819.473094177', 'threshold_z': '3080.686780090', 'outward_x': '0.498487727', 'outward_z': '0.866896756', 'shell_width': '23.517867467', 'shell_depth': '8.598069271', 'ground_storey_height': '3.706635846', 'upper_storey_height': '3.010613080', 'storeys': '2', 'door_width': '3.194133442', 'door_height': '2.654373333', 'door_local_x': '0.000000000', 'door_local_z': '4.299034636', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=318
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
