"""E05345 — Tambourins de fête ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E05345', 'entrance_id': '105345', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+09', 'plan_x': '663.940000000', 'plan_z': '2588.800000000', 'game_x': '3497.939941406', 'game_y': '0.879999995', 'game_z': '2370.800048828', 'angle_rad': '-2.442239194', 'sx': '1.381111092', 'sy': '1.081402063', 'sz': '0.978448287', 'threshold_x': '3501.164771729', 'threshold_z': '2366.966367188', 'outward_x': '0.643723052', 'outward_z': '-0.765258540', 'shell_width': '22.981688572', 'shell_depth': '10.019310461', 'ground_storey_height': '4.140688501', 'upper_storey_height': '3.363160417', 'storeys': '2', 'door_width': '3.121311068', 'door_height': '2.965204458', 'door_local_x': '0.000000000', 'door_local_z': '5.009655231', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=21
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
