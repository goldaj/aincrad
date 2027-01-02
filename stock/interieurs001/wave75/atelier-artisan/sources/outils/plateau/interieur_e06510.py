"""E06510 — Maison-atelier de compotiers à pied large et deux grains opposés ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E06510', 'entrance_id': '106510', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+10', 'plan_x': '-1417.020000000', 'plan_z': '2779.280000000', 'game_x': '1416.979980469', 'game_y': '0.639999986', 'game_z': '2561.280029297', 'angle_rad': '-2.840697890', 'sx': '0.922222215', 'sy': '1.023458719', 'sz': '0.918965489', 'threshold_x': '1418.374454956', 'threshold_z': '2556.786318359', 'outward_x': '0.296374888', 'outward_z': '-0.955071686', 'shell_width': '15.345777665', 'shell_depth': '9.410206605', 'ground_storey_height': '3.675240261', 'upper_storey_height': '3.182956617', 'storeys': '3', 'door_width': '2.084222207', 'door_height': '2.806323808', 'door_local_x': '0.000000000', 'door_local_z': '4.705103302', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=99
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
