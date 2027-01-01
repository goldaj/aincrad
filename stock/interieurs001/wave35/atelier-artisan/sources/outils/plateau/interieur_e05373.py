"""E05373 — Maison-atelier de montage de petits tabourets à pied central ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E05373', 'entrance_id': '105373', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+09', 'plan_x': '-1223.740000000', 'plan_z': '2592.660000000', 'game_x': '1610.260009766', 'game_y': '0.879999995', 'game_z': '2374.659912109', 'angle_rad': '0.101403630', 'sx': '0.975000026', 'sy': '1.089604139', 'sz': '1.027586168', 'threshold_x': '1609.727414627', 'threshold_z': '2379.894126587', 'outward_x': '-0.101229936', 'outward_z': '0.994863056', 'shell_width': '16.224000428', 'shell_depth': '10.522482365', 'ground_storey_height': '3.912768464', 'upper_storey_height': '3.388668873', 'storeys': '3', 'door_width': '2.203500058', 'door_height': '2.987694550', 'door_local_x': '0.000000000', 'door_local_z': '5.261241182', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=38
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
