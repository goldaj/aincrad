"""E05931 — Maison-atelier de pots à col incurvé et anneau de base ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E05931', 'entrance_id': '105931', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+09', 'plan_x': '1873.380000000', 'plan_z': '2683.940000000', 'game_x': '4707.379882812', 'game_y': '0.766240001', 'game_z': '2465.939941406', 'angle_rad': '0.289375595', 'sx': '0.972222236', 'sy': '0.916954875', 'sz': '1.198275813', 'threshold_x': '4705.629187927', 'threshold_z': '2471.820026855', 'outward_x': '-0.285353837', 'outward_z': '0.958422239', 'shell_width': '16.177778004', 'shell_depth': '12.270344326', 'ground_storey_height': '3.426660368', 'upper_storey_height': '2.851729661', 'storeys': '3', 'door_width': '2.197222253', 'door_height': '2.514290267', 'door_local_x': '0.000000000', 'door_local_z': '6.135172163', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=80
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
