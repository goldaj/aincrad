"""E08745 — Atelier des petits bouquets à fil de laine ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E08745', 'entrance_id': '108745', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+11', 'plan_x': '-675.520000000', 'plan_z': '3169.100000000', 'game_x': '2158.479980469', 'game_y': '0.159999996', 'game_z': '2951.100097656', 'angle_rad': '0.402123834', 'sx': '0.726111135', 'sy': '0.933396757', 'sz': '0.823275854', 'threshold_x': '2156.830272980', 'threshold_z': '2954.979033508', 'outward_x': '-0.391373643', 'outward_z': '0.920231857', 'shell_width': '12.082489288', 'shell_depth': '8.430344748', 'ground_storey_height': '3.488103680', 'upper_storey_height': '2.902863913', 'storeys': '3', 'door_width': '1.641011165', 'door_height': '2.559373907', 'door_local_x': '0.000000000', 'door_local_z': '4.215172374', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=301
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
