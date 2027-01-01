"""E08703 — Atelier des gaines de pinceau de voyage ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E08703', 'entrance_id': '108703', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+11', 'plan_x': '-1801.750000000', 'plan_z': '3162.750000000', 'game_x': '1032.250000000', 'game_y': '0.170000002', 'game_z': '2944.750000000', 'angle_rad': '0.685739856', 'sx': '0.949444430', 'sy': '1.036427379', 'sz': '0.851724125', 'threshold_x': '1029.488524170', 'threshold_z': '2948.125065613', 'outward_x': '-0.633245797', 'outward_z': '0.773950748', 'shell_width': '15.798755309', 'shell_depth': '8.721655038', 'ground_storey_height': '4.177838763', 'upper_storey_height': '3.223289148', 'storeys': '2', 'door_width': '2.145744411', 'door_height': '2.841883872', 'door_local_x': '0.000000000', 'door_local_z': '4.360827519', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=323
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
