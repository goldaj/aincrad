"""E05066 — Maison-atelier de montage de petits repose-pieds à quatre montants ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E05066', 'entrance_id': '105066', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+17_+09', 'plan_x': '1521.750000000', 'plan_z': '2544.600000000', 'game_x': '4355.750000000', 'game_y': '0.933600008', 'game_z': '2326.600097656', 'angle_rad': '0.419926223', 'sx': '1.052777762', 'sy': '1.011463881', 'sz': '1.194827546', 'threshold_x': '4353.255930481', 'threshold_z': '2332.186118774', 'outward_x': '-0.407693087', 'outward_z': '0.913119021', 'shell_width': '17.518221966', 'shell_depth': '12.235034074', 'ground_storey_height': '3.632166795', 'upper_storey_height': '3.145652668', 'storeys': '3', 'door_width': '2.379277743', 'door_height': '2.773433960', 'door_local_x': '0.000000000', 'door_local_z': '6.117517037', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=22
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
