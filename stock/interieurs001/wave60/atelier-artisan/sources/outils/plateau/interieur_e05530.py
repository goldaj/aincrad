"""E05530 — Maison-atelier de supports pour petits paniers à tige double ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E05530', 'entrance_id': '105530', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+09', 'plan_x': '-1795.060000000', 'plan_z': '2618.140000000', 'game_x': '1038.939941406', 'game_y': '0.839999974', 'game_z': '2400.139892578', 'angle_rad': '-2.478891113', 'sx': '0.866666680', 'sy': '1.164221883', 'sz': '1.063793128', 'threshold_x': '1042.290968323', 'threshold_z': '2395.846141663', 'outward_x': '0.615248808', 'outward_z': '-0.788332991', 'shell_width': '14.421333563', 'shell_depth': '10.893241633', 'ground_storey_height': '4.180720781', 'upper_storey_height': '3.620730056', 'storeys': '3', 'door_width': '1.958666698', 'door_height': '3.192296403', 'door_local_x': '0.000000000', 'door_local_z': '5.446620817', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=34
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
