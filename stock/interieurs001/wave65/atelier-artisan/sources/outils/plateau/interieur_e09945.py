"""E09945 — Maison-atelier de maquettes de pontons à deux piliers et croisée ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E09945', 'entrance_id': '109945', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+12', 'plan_x': '-2072.580000000', 'plan_z': '3346.180000000', 'game_x': '761.419982910', 'game_y': '-0.059999999', 'game_z': '3128.179931641', 'angle_rad': '-0.523598761', 'sx': '0.748333353', 'sy': '1.024863005', 'sz': '0.936206909', 'threshold_x': '763.816672516', 'threshold_z': '3132.331119995', 'outward_x': '0.499999988', 'outward_z': '0.866025411', 'shell_width': '12.452267000', 'shell_depth': '9.586758747', 'ground_storey_height': '3.680283050', 'upper_storey_height': '3.187323945', 'storeys': '3', 'door_width': '1.691233379', 'door_height': '2.810174359', 'door_local_x': '0.000000000', 'door_local_z': '4.793379374', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=370
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
