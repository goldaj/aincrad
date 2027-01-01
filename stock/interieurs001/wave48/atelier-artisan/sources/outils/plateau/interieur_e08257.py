"""E08257 — Maison-atelier de préparation des tartes à trois perles de crème ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E08257', 'entrance_id': '108257', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+14_+11', 'plan_x': '890.810000000', 'plan_z': '3089.320000000', 'game_x': '3724.810058594', 'game_y': '0.259999990', 'game_z': '2871.320068359', 'angle_rad': '-0.128630760', 'sx': '1.022222262', 'sy': '1.076071382', 'sz': '0.858620680', 'threshold_x': '3725.373979073', 'threshold_z': '2875.679887390', 'outward_x': '0.128276335', 'outward_z': '0.991738464', 'shell_width': '17.009778446', 'shell_depth': '8.792275766', 'ground_storey_height': '4.120277320', 'upper_storey_height': '3.346581997', 'storeys': '2', 'door_width': '2.310222313', 'door_height': '2.950587728', 'door_local_x': '0.000000000', 'door_local_z': '4.396137883', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=221
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
