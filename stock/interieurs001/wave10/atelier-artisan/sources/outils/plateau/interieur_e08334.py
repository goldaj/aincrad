"""E08334 — Atelier des pochettes à pièces de monnaie ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E08334', 'entrance_id': '108334', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+11', 'plan_x': '-986.980000000', 'plan_z': '3103.600000000', 'game_x': '1847.020019531', 'game_y': '0.247600004', 'game_z': '2885.600097656', 'angle_rad': '3.090629040', 'sx': '1.037222251', 'sy': '1.001788139', 'sz': '1.186206881', 'threshold_x': '1846.710632133', 'threshold_z': '2879.534603882', 'outward_x': '-0.050941555', 'outward_z': '-0.998701636', 'shell_width': '17.259378253', 'shell_depth': '12.146758463', 'ground_storey_height': '4.038207990', 'upper_storey_height': '3.115561113', 'storeys': '2', 'door_width': '2.344122287', 'door_height': '2.746903078', 'door_local_x': '0.000000000', 'door_local_z': '6.073379231', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=331
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
