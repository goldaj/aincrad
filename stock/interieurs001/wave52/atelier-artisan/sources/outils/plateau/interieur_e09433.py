"""E09433 — Maison-atelier de supports à serviettes à traverse arquée ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E09433', 'entrance_id': '109433', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+11', 'plan_x': '1027.070000000', 'plan_z': '3269.680000000', 'game_x': '3861.070068359', 'game_y': '0.039999999', 'game_z': '3051.679931641', 'angle_rad': '-0.512079620', 'sx': '0.731666651', 'sy': '1.011116982', 'sz': '1.035344837', 'threshold_x': '3863.667494507', 'threshold_z': '3056.300928650', 'outward_x': '0.489991167', 'outward_z': '0.871727398', 'shell_width': '12.174933078', 'shell_depth': '10.601931136', 'ground_storey_height': '3.871566922', 'upper_storey_height': '3.144573812', 'storeys': '2', 'door_width': '1.653566632', 'door_height': '2.772482763', 'door_local_x': '0.000000000', 'door_local_z': '5.300965568', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=321
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
