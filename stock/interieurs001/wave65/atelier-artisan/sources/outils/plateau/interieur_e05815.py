"""E05815 — Maison-atelier de chandeliers à trois coupelles en rangée ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E05815', 'entrance_id': '105815', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+09', 'plan_x': '1364.000000000', 'plan_z': '2664.330000000', 'game_x': '4198.000000000', 'game_y': '0.784679949', 'game_z': '2446.330078125', 'angle_rad': '-0.084124871', 'sx': '1.058888857', 'sy': '1.119653344', 'sz': '1.195689655', 'threshold_x': '4198.514399414', 'threshold_z': '2452.430359497', 'outward_x': '0.084025681', 'outward_z': '0.996463589', 'shell_width': '17.619910574', 'shell_depth': '12.243862066', 'ground_storey_height': '4.020675159', 'upper_storey_height': '3.482121900', 'storeys': '3', 'door_width': '2.393088816', 'door_height': '3.070089470', 'door_local_x': '0.000000000', 'door_local_z': '6.121931033', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=147
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
