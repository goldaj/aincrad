"""E09189 — Atelier des étuis à gourdes ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E09189', 'entrance_id': '109189', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+10_+11', 'plan_x': '-257.600000000', 'plan_z': '3234.520000000', 'game_x': '2576.399902344', 'game_y': '0.079999998', 'game_z': '3016.520019531', 'angle_rad': '0.313810202', 'sx': '0.857222200', 'sy': '0.941126227', 'sz': '1.122413843', 'threshold_x': '2574.625964203', 'threshold_z': '3021.986131592', 'outward_x': '-0.308684996', 'outward_z': '0.951164325', 'shell_width': '14.264177408', 'shell_depth': '11.493517753', 'ground_storey_height': '3.379584283', 'upper_storey_height': '2.926902567', 'storeys': '3', 'door_width': '1.937322172', 'door_height': '2.580568115', 'door_local_x': '0.000000000', 'door_local_z': '5.746758877', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=302
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
