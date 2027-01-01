"""E09636 — Maison-atelier de montage des plateaux de repas avec coupelle et deux pâtons ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E09636', 'entrance_id': '109636', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+12', 'plan_x': '-2303.450000000', 'plan_z': '3297.680000000', 'game_x': '530.549987793', 'game_y': '0.000000000', 'game_z': '3079.679931641', 'angle_rad': '-2.843315872', 'sx': '1.357777749', 'sy': '1.004721999', 'sz': '1.029310334', 'threshold_x': '532.098721466', 'threshold_z': '3074.642566223', 'outward_x': '0.293873515', 'outward_z': '-0.955844316', 'shell_width': '22.593421746', 'shell_depth': '10.540137824', 'ground_storey_height': '3.847080535', 'upper_storey_height': '3.124685417', 'storeys': '2', 'door_width': '3.068577713', 'door_height': '2.754947722', 'door_local_x': '0.000000000', 'door_local_z': '5.270068912', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=341
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
