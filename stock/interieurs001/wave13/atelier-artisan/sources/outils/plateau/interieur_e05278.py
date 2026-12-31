"""E05278 — Atelier des supports de livres inclinés ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E05278', 'entrance_id': '105278', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+09', 'plan_x': '1966.430000000', 'plan_z': '2577.750000000', 'game_x': '4800.430175781', 'game_y': '0.890999973', 'game_z': '2359.750000000', 'angle_rad': '0.305432632', 'sx': '0.962777775', 'sy': '0.966609657', 'sz': '1.174999970', 'threshold_x': '4798.621129761', 'threshold_z': '2365.487561035', 'outward_x': '-0.300705812', 'outward_z': '0.953716947', 'shell_width': '16.020622179', 'shell_depth': '12.031999690', 'ground_storey_height': '3.896403527', 'upper_storey_height': '3.006156033', 'storeys': '2', 'door_width': '2.175877772', 'door_height': '2.650443679', 'door_local_x': '0.000000000', 'door_local_z': '6.015999845', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=51
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
