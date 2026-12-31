"""E08269 — Atelier des ustensiles de dégustation ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E08269', 'entrance_id': '108269', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+11', 'plan_x': '1712.360000000', 'plan_z': '3091.130000000', 'game_x': '4546.359863281', 'game_y': '0.259999990', 'game_z': '2873.129882812', 'angle_rad': '-2.745228402', 'sx': '1.097777806', 'sy': '1.015429974', 'sz': '1.079310320', 'threshold_x': '4548.493296356', 'threshold_z': '2868.032246094', 'outward_x': '0.386067030', 'outward_z': '-0.922470731', 'shell_width': '18.267022687', 'shell_depth': '11.052137676', 'ground_storey_height': '3.794661811', 'upper_storey_height': '3.157987218', 'storeys': '3', 'door_width': '2.480977841', 'door_height': '2.784308988', 'door_local_x': '0.000000000', 'door_local_z': '5.526068838', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=244
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
