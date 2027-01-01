"""E05344 — Maison-atelier de petits coffrets à couvercle à deux niveaux ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E05344', 'entrance_id': '105344', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+09', 'plan_x': '-2009.970000000', 'plan_z': '2588.740000000', 'game_x': '824.030029297', 'game_y': '0.879999995', 'game_z': '2370.739990234', 'angle_rad': '-0.253596339', 'sx': '0.956111135', 'sy': '1.080065489', 'sz': '0.892241406', 'threshold_x': '825.176149826', 'threshold_z': '2375.162156372', 'outward_x': '0.250886889', 'outward_z': '0.968016409', 'shell_width': '15.909689292', 'shell_depth': '9.136552001', 'ground_storey_height': '4.135570757', 'upper_storey_height': '3.359003670', 'storeys': '2', 'door_width': '2.160811166', 'door_height': '2.961539570', 'door_local_x': '0.000000000', 'door_local_z': '4.568276001', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=20
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
