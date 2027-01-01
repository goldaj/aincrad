"""E08159 — Maison-atelier de préparation des godets à pousses ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E08159', 'entrance_id': '108159', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+11', 'plan_x': '2419.150000000', 'plan_z': '3071.140000000', 'game_x': '5253.149902344', 'game_y': '0.287440002', 'game_z': '2853.139892578', 'angle_rad': '0.657640081', 'sx': '0.792777755', 'sy': '0.970312417', 'sz': '1.220689680', 'threshold_x': '5249.329626770', 'threshold_z': '2858.086318970', 'outward_x': '-0.611250829', 'outward_z': '0.791436936', 'shell_width': '13.191821851', 'shell_depth': '12.499862320', 'ground_storey_height': '3.715326243', 'upper_storey_height': '3.017671615', 'storeys': '2', 'door_width': '1.791677727', 'door_height': '2.660596646', 'door_local_x': '0.000000000', 'door_local_z': '6.249931160', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=176
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
