"""E08464 — Maison-atelier de préparation des tartes à deux rangs de graines ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E08464', 'entrance_id': '108464', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+13_+11', 'plan_x': '660.340000000', 'plan_z': '3125.890000000', 'game_x': '3494.340087891', 'game_y': '0.209999993', 'game_z': '2907.889892578', 'angle_rad': '-0.139277284', 'sx': '1.317222168', 'sy': '1.012205243', 'sz': '0.826724122', 'threshold_x': '3494.927720451', 'threshold_z': '2912.081731873', 'outward_x': '0.138827434', 'outward_z': '0.990316588', 'shell_width': '21.918576881', 'shell_depth': '8.465655012', 'ground_storey_height': '3.634829028', 'upper_storey_height': '3.147958306', 'storeys': '3', 'door_width': '2.976922100', 'door_height': '2.775466777', 'door_local_x': '0.000000000', 'door_local_z': '4.232827506', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=234
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
