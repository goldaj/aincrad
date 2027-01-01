"""E05758 — Maison-atelier de décoration de pots à deux pastilles opposées ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E05758', 'entrance_id': '105758', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+05_+09', 'plan_x': '-1438.280000000', 'plan_z': '2655.680000000', 'game_x': '1395.719970703', 'game_y': '0.799279928', 'game_z': '2437.679931641', 'angle_rad': '0.345575205', 'sx': '1.195555516', 'sy': '0.978084385', 'sz': '0.893965496', 'threshold_x': '1394.169532166', 'threshold_z': '2441.986440125', 'outward_x': '-0.338737933', 'outward_z': '0.940880764', 'shell_width': '19.894043786', 'shell_depth': '9.154206679', 'ground_storey_height': '3.745085112', 'upper_storey_height': '3.041842439', 'storeys': '2', 'door_width': '2.701955466', 'door_height': '2.681907385', 'door_local_x': '0.000000000', 'door_local_z': '4.577103340', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=123
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
