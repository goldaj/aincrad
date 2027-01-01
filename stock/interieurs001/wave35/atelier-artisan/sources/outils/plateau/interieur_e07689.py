"""E07689 — Maison-atelier de préparation des plis à rabats roulés ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E07689', 'entrance_id': '107689', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+10', 'plan_x': '-1927.640000000', 'plan_z': '2983.330000000', 'game_x': '906.359985352', 'game_y': '0.389999986', 'game_z': '2765.330078125', 'angle_rad': '0.648040783', 'sx': '0.783888871', 'sy': '1.068948150', 'sz': '0.891379326', 'threshold_x': '903.605121765', 'threshold_z': '2768.968699341', 'outward_x': '-0.603625544', 'outward_z': '0.797267961', 'shell_width': '13.043910821', 'shell_depth': '9.127724302', 'ground_storey_height': '3.838592806', 'upper_storey_height': '3.324428746', 'storeys': '3', 'door_width': '1.771588850', 'door_height': '2.931055826', 'door_local_x': '0.000000000', 'door_local_z': '4.563862151', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=169
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
