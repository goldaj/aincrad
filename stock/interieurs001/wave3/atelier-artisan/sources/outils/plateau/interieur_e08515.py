"""E08515 — Sels parfumés du marché ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E08515', 'entrance_id': '108515', 'model': 'Rue7', 'bank': 'ville', 'role_hint': 'Epices', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+12_+11', 'plan_x': '270.320000000', 'plan_z': '3134.010000000', 'game_x': '3104.320068359', 'game_y': '0.205959991', 'game_z': '2916.010009766', 'angle_rad': '-3.078062669', 'sx': '0.776666683', 'sy': '1.015460849', 'sz': '1.162931086', 'threshold_x': '3104.698084641', 'threshold_z': '2910.067814331', 'outward_x': '0.063487258', 'outward_z': '-0.997982649', 'shell_width': '12.923733600', 'shell_depth': '11.908414318', 'ground_storey_height': '4.177605932', 'upper_storey_height': '3.158083240', 'storeys': '2', 'door_width': '1.443046696', 'door_height': '2.710265005', 'door_local_x': '0.000000000', 'door_local_z': '5.954207159', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=351
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
