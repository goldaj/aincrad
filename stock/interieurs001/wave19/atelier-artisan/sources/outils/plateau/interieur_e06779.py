"""E06779 — Atelier des étuis de voyage à bord perlés ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E06779', 'entrance_id': '106779', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+10', 'plan_x': '-1704.540000000', 'plan_z': '2823.910000000', 'game_x': '1129.459960938', 'game_y': '0.589999974', 'game_z': '2605.909912109', 'angle_rad': '0.594284597', 'sx': '0.978888896', 'sy': '0.963768899', 'sz': '0.981034460', 'threshold_x': '1126.647560120', 'threshold_z': '2610.071629333', 'outward_x': '-0.559916151', 'outward_z': '0.828549277', 'shell_width': '16.288711233', 'shell_depth': '10.045792873', 'ground_storey_height': '3.690271116', 'upper_storey_height': '2.997321277', 'storeys': '2', 'door_width': '2.212288905', 'door_height': '2.642654322', 'door_local_x': '0.000000000', 'door_local_z': '5.022896437', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=185
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
