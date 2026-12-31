"""E06126 — Épices des voyages ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E06126', 'entrance_id': '106126', 'model': 'Rue7', 'bank': 'ville', 'role_hint': 'Epices', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+06_+09', 'plan_x': '-1256.320000000', 'plan_z': '2715.070000000', 'game_x': '1577.680053711', 'game_y': '0.721719980', 'game_z': '2497.070068359', 'angle_rad': '-2.671226419', 'sx': '0.697777769', 'sy': '1.089928389', 'sz': '1.053448254', 'threshold_x': '1580.124527130', 'threshold_z': '2492.262151489', 'outward_x': '0.453212778', 'outward_z': '-0.891402366', 'shell_width': '11.611022070', 'shell_depth': '10.787310124', 'ground_storey_height': '4.483965391', 'upper_storey_height': '3.389677289', 'storeys': '2', 'door_width': '1.296471094', 'door_height': '2.909018869', 'door_local_x': '0.000000000', 'door_local_z': '5.393655062', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=125
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
