"""E05934 — Cartons et couvertures illustrées ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E05934', 'entrance_id': '105934', 'model': 'Rue4', 'bank': 'ville', 'role_hint': 'Livre', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+05_+09', 'plan_x': '-1324.450000000', 'plan_z': '2684.570000000', 'game_x': '1509.550048828', 'game_y': '0.763719976', 'game_z': '2466.570068359', 'angle_rad': '-2.747322780', 'sx': '0.748888915', 'sy': '1.000360966', 'sz': '0.975000012', 'threshold_x': '1511.467646637', 'threshold_z': '2461.961068115', 'outward_x': '0.384134182', 'outward_z': '-0.923277277', 'shell_width': '12.461511550', 'shell_depth': '9.984000122', 'ground_storey_height': '3.956427619', 'upper_storey_height': '3.111122603', 'storeys': '2', 'door_width': '1.391435605', 'door_height': '2.669963418', 'door_local_x': '0.000000000', 'door_local_z': '4.992000061', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=72
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
