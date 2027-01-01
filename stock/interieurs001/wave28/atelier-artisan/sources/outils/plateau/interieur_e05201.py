"""E05201 — Maison-atelier de tournage de supports de petites cloches de table ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E05201', 'entrance_id': '105201', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+09', 'plan_x': '-1761.900000000', 'plan_z': '2566.320000000', 'game_x': '1072.099975586', 'game_y': '0.909999967', 'game_z': '2348.320068359', 'angle_rad': '0.610167108', 'sx': '1.278888922', 'sy': '1.075033188', 'sz': '0.986206891', 'threshold_x': '1069.206658936', 'threshold_z': '2352.458298645', 'outward_x': '-0.573004422', 'outward_z': '0.819552276', 'shell_width': '21.280711660', 'shell_depth': '10.098758565', 'ground_storey_height': '4.116302076', 'upper_storey_height': '3.343353214', 'storeys': '2', 'door_width': '2.890288963', 'door_height': '2.947741001', 'door_local_x': '0.000000000', 'door_local_z': '5.049379282', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=71
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
