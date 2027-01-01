"""E05461 — Maison-atelier de poignées tournées à bouton et trois bandes ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E05461', 'entrance_id': '105461', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+09', 'plan_x': '1274.810000000', 'plan_z': '2607.270000000', 'game_x': '4108.810058594', 'game_y': '0.859999955', 'game_z': '2389.270019531', 'angle_rad': '-0.122347588', 'sx': '1.058888871', 'sy': '1.086807728', 'sz': '0.901724157', 'threshold_x': '4109.373508110', 'threshold_z': '2393.852335815', 'outward_x': '0.122042581', 'outward_z': '0.992524865', 'shell_width': '17.619910820', 'shell_depth': '9.233655373', 'ground_storey_height': '3.902726551', 'upper_storey_height': '3.379972034', 'storeys': '3', 'door_width': '2.393088849', 'door_height': '2.980026790', 'door_local_x': '0.000000000', 'door_local_z': '4.616827686', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=51
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
