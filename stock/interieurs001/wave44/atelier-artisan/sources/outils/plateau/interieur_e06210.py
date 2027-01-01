"""E06210 — Maison-atelier de montage de pots à deux anses étagées ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E06210', 'entrance_id': '106210', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+09', 'plan_x': '-1701.430000000', 'plan_z': '2729.560000000', 'game_x': '1132.569946289', 'game_y': '0.709999979', 'game_z': '2511.560058594', 'angle_rad': '-2.482207284', 'sx': '0.809999999', 'sy': '1.071725488', 'sz': '1.227586196', 'threshold_x': '1136.420481262', 'threshold_z': '2506.592399292', 'outward_x': '0.612631183', 'outward_z': '-0.790368922', 'shell_width': '13.478399991', 'shell_depth': '12.570482651', 'ground_storey_height': '4.005038148', 'upper_storey_height': '3.333066267', 'storeys': '3', 'door_width': '1.830599999', 'door_height': '2.938671287', 'door_local_x': '0.000000000', 'door_local_z': '6.285241325', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=79
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
