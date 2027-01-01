"""E08085 — Maison-atelier de pots à fleur à deux feuilles en arc ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E08085', 'entrance_id': '108085', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+11', 'plan_x': '-2478.980000000', 'plan_z': '3059.980000000', 'game_x': '355.019989014', 'game_y': '0.299999982', 'game_z': '2841.979980469', 'angle_rad': '0.244869690', 'sx': '0.760000029', 'sy': '1.106637239', 'sz': '1.246551706', 'threshold_x': '353.472717743', 'threshold_z': '2848.171932983', 'outward_x': '-0.242429904', 'outward_z': '0.970168924', 'shell_width': '12.646400474', 'shell_depth': '12.764689472', 'ground_storey_height': '3.973934327', 'upper_storey_height': '3.441641815', 'storeys': '3', 'door_width': '1.717600064', 'door_height': '3.034399311', 'door_local_x': '0.000000000', 'door_local_z': '6.382344736', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=210
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
