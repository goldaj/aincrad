"""E08375 — Maison-atelier de présentation des petits plateaux à pain et ramequin ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E08375', 'entrance_id': '108375', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+11', 'plan_x': '-1916.160000000', 'plan_z': '3109.560000000', 'game_x': '917.840026855', 'game_y': '0.239999995', 'game_z': '2891.560058594', 'angle_rad': '-0.521329824', 'sx': '0.880555573', 'sy': '1.122671485', 'sz': '1.184482723', 'threshold_x': '920.860378418', 'threshold_z': '2896.818980713', 'outward_x': '0.498033745', 'outward_z': '0.867157650', 'shell_width': '14.652444736', 'shell_depth': '12.129103086', 'ground_storey_height': '4.195423339', 'upper_storey_height': '3.491508318', 'storeys': '3', 'door_width': '1.990055595', 'door_height': '3.078365212', 'door_local_x': '0.000000000', 'door_local_z': '6.064551543', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=253
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
