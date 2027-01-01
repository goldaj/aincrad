"""E07137 — Maison-atelier de montage des carnets à trois onglets frontaux ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E07137', 'entrance_id': '107137', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+10', 'plan_x': '1395.280000000', 'plan_z': '2887.710000000', 'game_x': '4229.279785156', 'game_y': '0.509999990', 'game_z': '2669.709960938', 'angle_rad': '-0.285710394', 'sx': '0.948888866', 'sy': '1.048599601', 'sz': '1.262069019', 'threshold_x': '4231.100971222', 'threshold_z': '2675.909804077', 'outward_x': '0.281839118', 'outward_z': '0.959461678', 'shell_width': '15.789510735', 'shell_depth': '12.923586753', 'ground_storey_height': '3.765521166', 'upper_storey_height': '3.261144758', 'storeys': '3', 'door_width': '2.144488838', 'door_height': '2.875260105', 'door_local_x': '0.000000000', 'door_local_z': '6.461793377', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=188
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
