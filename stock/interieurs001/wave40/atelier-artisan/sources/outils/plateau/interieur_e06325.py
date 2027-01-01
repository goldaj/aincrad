"""E06325 — Maison-atelier de montage des petites théières à anse haute ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E06325', 'entrance_id': '106325', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+09', 'plan_x': '-1611.470000000', 'plan_z': '2747.700000000', 'game_x': '1222.530029297', 'game_y': '0.680000007', 'game_z': '2529.699951172', 'angle_rad': '-2.794970253', 'sx': '1.434444414', 'sy': '1.030377269', 'sz': '1.184482803', 'threshold_x': '1224.590297089', 'threshold_z': '2523.996085205', 'outward_x': '0.339723033', 'outward_z': '-0.940525524', 'shell_width': '23.869155055', 'shell_depth': '12.129103898', 'ground_storey_height': '3.850519853', 'upper_storey_height': '3.204473306', 'storeys': '3', 'door_width': '3.241844376', 'door_height': '2.825294471', 'door_local_x': '0.000000000', 'door_local_z': '6.064551949', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=97
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
