"""E05510 — Maison-atelier de montage de coupelles à double pied incurvé ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E05510', 'entrance_id': '105510', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+12_+09', 'plan_x': '426.180000000', 'plan_z': '2615.170000000', 'game_x': '3260.179931641', 'game_y': '0.849999964', 'game_z': '2397.169921875', 'angle_rad': '-2.493202856', 'sx': '1.052777771', 'sy': '1.032860518', 'sz': '1.061206887', 'threshold_x': '3263.461170044', 'threshold_z': '2392.839207764', 'outward_x': '0.603903766', 'outward_z': '-0.797057239', 'shell_width': '17.518222108', 'shell_depth': '10.866758518', 'ground_storey_height': '4.163460746', 'upper_storey_height': '3.212196209', 'storeys': '2', 'door_width': '2.379277762', 'door_height': '2.832103539', 'door_local_x': '0.000000000', 'door_local_z': '5.433379259', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=122
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
