"""E05653 — Maison-atelier de montage de dessous-de-plat à cadre carré ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E05653', 'entrance_id': '105653', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+09', 'plan_x': '2108.620000000', 'plan_z': '2638.630000000', 'game_x': '4942.620117188', 'game_y': '0.819999993', 'game_z': '2420.629882812', 'angle_rad': '-2.869321289', 'sx': '1.363333365', 'sy': '1.000716686', 'sz': '1.206034480', 'threshold_x': '4944.280669250', 'threshold_z': '2414.682453613', 'outward_x': '0.268919822', 'outward_z': '-0.963162567', 'shell_width': '22.685867194', 'shell_depth': '12.349793073', 'ground_storey_height': '3.831744192', 'upper_storey_height': '3.112228894', 'storeys': '2', 'door_width': '3.081133405', 'door_height': '2.743965154', 'door_local_x': '0.000000000', 'door_local_z': '6.174896536', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=71
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
