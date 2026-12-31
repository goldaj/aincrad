"""E06085 — Atelier des fabricants de tasses à pied carré ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E06085', 'entrance_id': '106085', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+17_+09', 'plan_x': '1600.710000000', 'plan_z': '2709.260000000', 'game_x': '4434.709960938', 'game_y': '0.729999959', 'game_z': '2491.260009766', 'angle_rad': '0.243124382', 'sx': '1.342777726', 'sy': '1.048240900', 'sz': '1.235344859', 'threshold_x': '4433.187312317', 'threshold_z': '2497.398961792', 'outward_x': '-0.240736292', 'outward_z': '0.970590561', 'shell_width': '22.343821361', 'shell_depth': '12.649931352', 'ground_storey_height': '4.013714406', 'upper_storey_height': '3.260029199', 'storeys': '2', 'door_width': '3.034677661', 'door_height': '2.874276548', 'door_local_x': '0.000000000', 'door_local_z': '6.324965676', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=148
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
