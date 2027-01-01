"""E05443 — Maison-atelier de boîtes à monnaie à couvercle bombé ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E05443', 'entrance_id': '105443', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+09_+09', 'plan_x': '-483.030000000', 'plan_z': '2604.940000000', 'game_x': '2350.969970703', 'game_y': '0.862239957', 'game_z': '2386.939941406', 'angle_rad': '-2.489537623', 'sx': '0.712777757', 'sy': '1.087406397', 'sz': '1.231034481', 'threshold_x': '2354.794701233', 'threshold_z': '2381.930156860', 'outward_x': '0.606821103', 'outward_z': '-0.794838442', 'shell_width': '11.860621881', 'shell_depth': '12.605793084', 'ground_storey_height': '4.163679094', 'upper_storey_height': '3.381833894', 'storeys': '2', 'door_width': '1.610877731', 'door_height': '2.981668340', 'door_local_x': '0.000000000', 'door_local_z': '6.302896542', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=66
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
