"""E06082 — Atelier des tirelires en forme de poire ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E06082', 'entrance_id': '106082', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+09', 'plan_x': '2092.350000000', 'plan_z': '2708.390000000', 'game_x': '4926.350097656', 'game_y': '0.729999959', 'game_z': '2490.389892578', 'angle_rad': '0.212581106', 'sx': '1.367777793', 'sy': '0.989466190', 'sz': '1.231896535', 'threshold_x': '4925.019358673', 'threshold_z': '2496.555222778', 'outward_x': '-0.210983605', 'outward_z': '0.977489600', 'shell_width': '22.759822479', 'shell_depth': '12.614620520', 'ground_storey_height': '3.988538213', 'upper_storey_height': '3.077239852', 'storeys': '2', 'door_width': '3.091177813', 'door_height': '2.713116294', 'door_local_x': '0.000000000', 'door_local_z': '6.307310260', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=134
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
