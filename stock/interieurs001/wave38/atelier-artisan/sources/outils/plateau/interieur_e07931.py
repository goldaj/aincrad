"""E07931 — Maison-atelier de préparation des pots de fleurs à corolles hautes ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E07931', 'entrance_id': '107931', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+10', 'plan_x': '1127.170000000', 'plan_z': '3029.780000000', 'game_x': '3961.169921875', 'game_y': '0.329999983', 'game_z': '2811.780029297', 'angle_rad': '2.989574479', 'sx': '0.939999979', 'sy': '0.995327175', 'sz': '1.173275816', 'threshold_x': '3960.260235672', 'threshold_z': '2805.842135010', 'outward_x': '-0.151433339', 'outward_z': '-0.988467472', 'shell_width': '15.641599645', 'shell_depth': '12.014344352', 'ground_storey_height': '3.811107752', 'upper_storey_height': '3.095467513', 'storeys': '2', 'door_width': '2.124399952', 'door_height': '2.729187113', 'door_local_x': '0.000000000', 'door_local_z': '6.007172176', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=250
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
