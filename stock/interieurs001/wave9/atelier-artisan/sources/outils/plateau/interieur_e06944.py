"""E06944 — Atelier des ceintures de tissu ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E06944', 'entrance_id': '106944', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+10', 'plan_x': '1243.490000000', 'plan_z': '2852.170000000', 'game_x': '4077.489990234', 'game_y': '0.560000002', 'game_z': '2634.169921875', 'angle_rad': '-0.193557022', 'sx': '1.395000011', 'sy': '1.037487626', 'sz': '1.154310343', 'threshold_x': '4078.626796112', 'threshold_z': '2639.969627686', 'outward_x': '0.192350703', 'outward_z': '0.981326249', 'shell_width': '23.212800189', 'shell_depth': '11.820137917', 'ground_storey_height': '3.877091259', 'upper_storey_height': '3.226586517', 'storeys': '3', 'door_width': '3.152700026', 'door_height': '2.844791071', 'door_local_x': '0.000000000', 'door_local_z': '5.910068958', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=156
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
