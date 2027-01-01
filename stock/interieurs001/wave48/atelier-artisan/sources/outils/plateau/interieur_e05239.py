"""E05239 — Maison-atelier de montage de petits métiers à filer à volant ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E05239', 'entrance_id': '105239', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+09', 'plan_x': '-1057.320000000', 'plan_z': '2571.540000000', 'game_x': '1776.680053711', 'game_y': '0.905839980', 'game_z': '2353.540039062', 'angle_rad': '2.487617781', 'sx': '1.412777738', 'sy': '0.969527543', 'sz': '0.827586220', 'threshold_x': '1774.102344971', 'threshold_z': '2350.177059326', 'outward_x': '-0.608345948', 'outward_z': '-0.793671977', 'shell_width': '23.508621556', 'shell_depth': '8.474482888', 'ground_storey_height': '3.712320961', 'upper_storey_height': '3.015230657', 'storeys': '2', 'door_width': '3.192877687', 'door_height': '2.658444522', 'door_local_x': '0.000000000', 'door_local_z': '4.237241444', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=1
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
