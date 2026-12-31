"""E06725 — Atelier des bandes de ceinture colorées ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E06725', 'entrance_id': '106725', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+10', 'plan_x': '-1374.680000000', 'plan_z': '2814.220000000', 'game_x': '1459.319946289', 'game_y': '0.605120003', 'game_z': '2596.219970703', 'angle_rad': '0.367566345', 'sx': '1.035000012', 'sy': '1.069016457', 'sz': '1.243965504', 'threshold_x': '1457.031238251', 'threshold_z': '2602.163647461', 'outward_x': '-0.359345400', 'outward_z': '0.933204631', 'shell_width': '17.222400194', 'shell_depth': '12.738206763', 'ground_storey_height': '3.838838096', 'upper_storey_height': '3.324641180', 'storeys': '3', 'door_width': '2.339100026', 'door_height': '2.931243124', 'door_local_x': '0.000000000', 'door_local_z': '6.369103382', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=142
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
