"""E05871 — Maison-atelier de pots à deux collerettes étroites ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E05871', 'entrance_id': '105871', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+09', 'plan_x': '-1987.130000000', 'plan_z': '2674.730000000', 'game_x': '846.869995117', 'game_y': '0.773079991', 'game_z': '2456.729980469', 'angle_rad': '2.887123628', 'sx': '1.169999947', 'sy': '0.986292005', 'sz': '0.878448285', 'threshold_x': '845.737793427', 'threshold_z': '2452.377162781', 'outward_x': '-0.251731568', 'outward_z': '-0.967797095', 'shell_width': '19.468799112', 'shell_depth': '8.995310443', 'ground_storey_height': '3.685773221', 'upper_storey_height': '3.067368134', 'storeys': '3', 'door_width': '2.644199879', 'door_height': '2.704412677', 'door_local_x': '0.000000000', 'door_local_z': '4.497655222', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=117
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
