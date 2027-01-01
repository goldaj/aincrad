"""E05615 — Maison-atelier de montage de coupelles à anse mobile ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E05615', 'entrance_id': '105615', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+17_+09', 'plan_x': '1739.290000000', 'plan_z': '2631.640000000', 'game_x': '4573.290039062', 'game_y': '0.829999983', 'game_z': '2413.639892578', 'angle_rad': '0.303687290', 'sx': '0.959999984', 'sy': '1.080277920', 'sz': '1.148275863', 'threshold_x': '4571.531926727', 'threshold_z': '2419.250036011', 'outward_x': '-0.299040792', 'outward_z': '0.954240329', 'shell_width': '15.974399725', 'shell_depth': '11.758344836', 'ground_storey_height': '4.136384155', 'upper_storey_height': '3.359664330', 'storeys': '2', 'door_width': '2.169599963', 'door_height': '2.962122056', 'door_local_x': '0.000000000', 'door_local_z': '5.879172418', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=141
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
