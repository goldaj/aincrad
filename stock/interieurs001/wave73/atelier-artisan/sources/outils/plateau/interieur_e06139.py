"""E06139 — Maison-atelier de chandeliers à trois coupelles et barre oblongue ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E06139', 'entrance_id': '106139', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+09', 'plan_x': '1294.330000000', 'plan_z': '2717.010000000', 'game_x': '4128.330078125', 'game_y': '0.719999969', 'game_z': '2499.010009766', 'angle_rad': '3.064274566', 'sx': '1.412222183', 'sy': '1.116981506', 'sz': '0.920689677', 'threshold_x': '4127.965969048', 'threshold_z': '2494.310161743', 'outward_x': '-0.077241075', 'outward_z': '-0.997012445', 'shell_width': '23.499377119', 'shell_depth': '9.427862293', 'ground_storey_height': '4.011080589', 'upper_storey_height': '3.473812485', 'storeys': '3', 'door_width': '3.191622133', 'door_height': '3.062763290', 'door_local_x': '0.000000000', 'door_local_z': '4.713931147', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=83
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
