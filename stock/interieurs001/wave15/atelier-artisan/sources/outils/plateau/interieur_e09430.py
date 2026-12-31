"""E09430 — Atelier des petites décorations de pluie ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E09430', 'entrance_id': '109430', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+11', 'plan_x': '-2326.870000000', 'plan_z': '3269.130000000', 'game_x': '507.130004883', 'game_y': '0.039999999', 'game_z': '3051.129882812', 'angle_rad': '-2.768092191', 'sx': '1.219444455', 'sy': '1.000056982', 'sz': '1.250862089', 'threshold_x': '509.466826782', 'threshold_z': '3045.167015991', 'outward_x': '0.364876787', 'outward_z': '-0.931055815', 'shell_width': '20.291555729', 'shell_depth': '12.808827787', 'ground_storey_height': '4.031229695', 'upper_storey_height': '3.110177214', 'storeys': '2', 'door_width': '2.755944468', 'door_height': '2.742156245', 'door_local_x': '0.000000000', 'door_local_z': '6.404413893', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=307
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
