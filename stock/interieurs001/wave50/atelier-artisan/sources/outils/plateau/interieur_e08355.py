"""E08355 — Maison-atelier de préparation des tartes à trois perles et liséré ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E08355', 'entrance_id': '108355', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+11', 'plan_x': '-910.010000000', 'plan_z': '3106.930000000', 'game_x': '1923.989990234', 'game_y': '0.239999995', 'game_z': '2888.929931641', 'angle_rad': '-2.646617282', 'sx': '1.098333299', 'sy': '1.058993459', 'sz': '1.165517278', 'threshold_x': '1926.824587708', 'threshold_z': '2883.678693848', 'outward_x': '0.475009979', 'outward_z': '-0.879980409', 'shell_width': '18.276266100', 'shell_depth': '11.934896932', 'ground_storey_height': '4.054885954', 'upper_storey_height': '3.293469657', 'storeys': '2', 'door_width': '2.482233256', 'door_height': '2.903760064', 'door_local_x': '0.000000000', 'door_local_z': '5.967448466', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=222
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
