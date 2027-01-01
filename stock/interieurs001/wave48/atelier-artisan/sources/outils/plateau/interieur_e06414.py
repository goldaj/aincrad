"""E06414 — Maison-atelier de montage de petits bougeoirs à cloche décorative ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E06414', 'entrance_id': '106414', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+09', 'plan_x': '1995.700000000', 'plan_z': '2763.820000000', 'game_x': '4829.700195312', 'game_y': '0.666719973', 'game_z': '2545.820068359', 'angle_rad': '0.312937527', 'sx': '0.757222218', 'sy': '1.111375570', 'sz': '0.846551756', 'threshold_x': '4828.365846252', 'threshold_z': '2549.943908691', 'outward_x': '-0.307854821', 'outward_z': '0.951433344', 'shell_width': '12.600177709', 'shell_depth': '8.668689981', 'ground_storey_height': '4.153210506', 'upper_storey_height': '3.456378024', 'storeys': '3', 'door_width': '1.711322213', 'door_height': '3.047391814', 'door_local_x': '0.000000000', 'door_local_z': '4.334344991', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=67
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
