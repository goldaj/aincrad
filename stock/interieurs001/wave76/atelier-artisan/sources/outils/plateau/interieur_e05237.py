"""E05237 — Maison-atelier de poignées à gorge basse et pommeau polygonal ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E05237', 'entrance_id': '105237', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+09', 'plan_x': '-2213.660000000', 'plan_z': '2571.320000000', 'game_x': '620.340026855', 'game_y': '0.906719983', 'game_z': '2353.320068359', 'angle_rad': '0.687485220', 'sx': '1.252222226', 'sy': '1.028639793', 'sz': '1.180172410', 'threshold_x': '616.505493774', 'threshold_z': '2357.989967041', 'outward_x': '-0.634595657', 'outward_z': '0.772844326', 'shell_width': '20.836977835', 'shell_depth': '12.084965477', 'ground_storey_height': '3.693845498', 'upper_storey_height': '3.199069757', 'storeys': '3', 'door_width': '2.830022230', 'door_height': '2.820530313', 'door_local_x': '0.000000000', 'door_local_z': '6.042482739', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=118
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
