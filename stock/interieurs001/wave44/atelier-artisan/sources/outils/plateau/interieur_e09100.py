"""E09100 — Maison-atelier de montage des boîtes à fil et pelotes compartimentées ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E09100', 'entrance_id': '109100', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+11', 'plan_x': '757.200000000', 'plan_z': '3222.500000000', 'game_x': '3591.199951172', 'game_y': '0.099999994', 'game_z': '3004.500000000', 'angle_rad': '-0.191986213', 'sx': '1.027222265', 'sy': '0.966790438', 'sz': '1.121551775', 'threshold_x': '3592.295642242', 'threshold_z': '3010.136842041', 'outward_x': '0.190808990', 'outward_z': '0.981627184', 'shell_width': '17.092978484', 'shell_depth': '11.484690177', 'ground_storey_height': '3.701840586', 'upper_storey_height': '3.006718261', 'storeys': '2', 'door_width': '2.321522318', 'door_height': '2.650939380', 'door_local_x': '0.000000000', 'door_local_z': '5.742345089', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=365
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
