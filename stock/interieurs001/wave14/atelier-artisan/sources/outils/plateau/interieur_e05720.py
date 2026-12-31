"""E05720 — Atelier des petites coupes à manche ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E05720', 'entrance_id': '105720', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+09', 'plan_x': '-1004.360000000', 'plan_z': '2649.740000000', 'game_x': '1829.640014648', 'game_y': '0.810000002', 'game_z': '2431.739990234', 'angle_rad': '-0.651705931', 'sx': '1.015555566', 'sy': '1.123541474', 'sz': '1.172413771', 'threshold_x': '1833.280949402', 'threshold_z': '2436.512484741', 'outward_x': '0.606543589', 'outward_z': '0.795050234', 'shell_width': '16.898844622', 'shell_depth': '12.005517015', 'ground_storey_height': '4.034637434', 'upper_storey_height': '3.494213985', 'storeys': '3', 'door_width': '2.295155580', 'door_height': '3.080750723', 'door_local_x': '0.000000000', 'door_local_z': '6.002758507', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=127
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
