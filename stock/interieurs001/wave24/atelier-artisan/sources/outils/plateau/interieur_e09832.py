"""E09832 — Maison-atelier de montage des supports de linge sur tablette ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E09832', 'entrance_id': '109832', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+12', 'plan_x': '-816.880000000', 'plan_z': '3327.460000000', 'game_x': '2017.119995117', 'game_y': '-0.037839998', 'game_z': '3109.459960938', 'angle_rad': '0.388684839', 'sx': '1.057777767', 'sy': '1.033367276', 'sz': '1.087068990', 'threshold_x': '2015.010717163', 'threshold_z': '3114.610592041', 'outward_x': '-0.378971682', 'outward_z': '0.925408269', 'shell_width': '17.601422051', 'shell_depth': '11.131586455', 'ground_storey_height': '3.956763301', 'upper_storey_height': '3.213772229', 'storeys': '2', 'door_width': '2.390577754', 'door_height': '2.833493071', 'door_local_x': '0.000000000', 'door_local_z': '5.565793228', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=343
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
