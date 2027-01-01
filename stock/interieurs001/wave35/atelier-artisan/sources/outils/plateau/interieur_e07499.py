"""E07499 — Maison-atelier de montage de bobines de laine sur plateau haut ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E07499', 'entrance_id': '107499', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+09_+10', 'plan_x': '-416.930000000', 'plan_z': '2948.030000000', 'game_x': '2417.070068359', 'game_y': '0.429999977', 'game_z': '2730.030029297', 'angle_rad': '-2.827956996', 'sx': '1.414999992', 'sy': '1.019685388', 'sz': '0.899137926', 'threshold_x': '2418.490362091', 'threshold_z': '2725.651014404', 'outward_x': '0.308518972', 'outward_z': '-0.951218189', 'shell_width': '23.545599859', 'shell_depth': '9.207172359', 'ground_storey_height': '4.110351797', 'upper_storey_height': '3.171221555', 'storeys': '2', 'door_width': '3.197899981', 'door_height': '2.795977333', 'door_local_x': '0.000000000', 'door_local_z': '4.603586180', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=151
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
