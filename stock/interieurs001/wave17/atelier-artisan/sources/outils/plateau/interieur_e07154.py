"""E07154 — Atelier des petits chevalets de notes ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E07154', 'entrance_id': '107154', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+10', 'plan_x': '810.350000000', 'plan_z': '2890.500000000', 'game_x': '3644.350097656', 'game_y': '0.509999990', 'game_z': '2672.500000000', 'angle_rad': '-0.530231014', 'sx': '0.753888913', 'sy': '1.086747169', 'sz': '1.085344858', 'threshold_x': '3647.160436707', 'threshold_z': '2677.293940125', 'outward_x': '0.505732648', 'outward_z': '0.862690262', 'shell_width': '12.544711516', 'shell_depth': '11.113931347', 'ground_storey_height': '3.902509086', 'upper_storey_height': '3.379783697', 'storeys': '3', 'door_width': '1.703788944', 'door_height': '2.979860739', 'door_local_x': '0.000000000', 'door_local_z': '5.556965673', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=227
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
