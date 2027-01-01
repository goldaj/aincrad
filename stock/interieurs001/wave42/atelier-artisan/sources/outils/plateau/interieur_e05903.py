"""E05903 — Maison-atelier de montage des petits pots à anse diagonale ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E05903', 'entrance_id': '105903', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+09', 'plan_x': '-1650.460000000', 'plan_z': '2679.060000000', 'game_x': '1183.540039062', 'game_y': '0.769999981', 'game_z': '2461.060058594', 'angle_rad': '0.618544704', 'sx': '0.907777795', 'sy': '1.006259799', 'sz': '0.900862099', 'threshold_x': '1180.865530396', 'threshold_z': '2464.817899170', 'outward_x': '-0.579850111', 'outward_z': '0.814723173', 'shell_width': '15.105422502', 'shell_depth': '9.224827891', 'ground_storey_height': '3.613478938', 'upper_storey_height': '3.129467975', 'storeys': '3', 'door_width': '2.051577816', 'door_height': '2.759164369', 'door_local_x': '0.000000000', 'door_local_z': '4.612413946', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=160
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
