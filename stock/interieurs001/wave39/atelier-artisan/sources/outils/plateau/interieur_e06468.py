"""E06468 — Maison-atelier de montage des petites coupelles à anse circulaire ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E06468', 'entrance_id': '106468', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+09', 'plan_x': '2421.060000000', 'plan_z': '2772.060000000', 'game_x': '5255.060058594', 'game_y': '0.653759956', 'game_z': '2554.060058594', 'angle_rad': '-2.958507620', 'sx': '1.202222246', 'sy': '1.014786243', 'sz': '0.969827607', 'threshold_x': '5255.964100113', 'threshold_z': '2549.177531433', 'outward_x': '0.182063907', 'outward_z': '-0.983286700', 'shell_width': '20.004978175', 'shell_depth': '9.931034698', 'ground_storey_height': '4.090603347', 'upper_storey_height': '3.155985217', 'storeys': '2', 'door_width': '2.717022276', 'door_height': '2.782543880', 'door_local_x': '0.000000000', 'door_local_z': '4.965517349', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=143
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
