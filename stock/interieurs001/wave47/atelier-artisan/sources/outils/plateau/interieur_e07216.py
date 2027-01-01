"""E07216 — Maison-atelier de préparation des plis à rabats étroits divergents ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E07216', 'entrance_id': '107216', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+12_+10', 'plan_x': '352.290000000', 'plan_z': '2900.920000000', 'game_x': '3186.290039062', 'game_y': '0.498319983', 'game_z': '2682.919921875', 'angle_rad': '2.678905878', 'sx': '0.876111133', 'sy': '1.031237721', 'sz': '0.970689637', 'threshold_x': '3184.071690521', 'threshold_z': '2678.472546997', 'outward_x': '-0.446353994', 'outward_z': '-0.894856476', 'shell_width': '14.578489255', 'shell_depth': '9.939861881', 'ground_storey_height': '3.948609235', 'upper_storey_height': '3.207149314', 'storeys': '2', 'door_width': '1.980011161', 'door_height': '2.827653832', 'door_local_x': '0.000000000', 'door_local_z': '4.969930941', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=181
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
