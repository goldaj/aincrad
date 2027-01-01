"""E05178 — Maison-atelier de tournage de supports de sabliers décoratifs ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E05178', 'entrance_id': '105178', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+09', 'plan_x': '528.040000000', 'plan_z': '2562.600000000', 'game_x': '3362.040039062', 'game_y': '0.919999957', 'game_z': '2344.600097656', 'angle_rad': '-2.477145787', 'sx': '1.007777773', 'sy': '1.047577262', 'sz': '0.922413804', 'threshold_x': '3364.952204285', 'threshold_z': '2340.882068176', 'outward_x': '0.616623768', 'outward_z': '-0.787257981', 'shell_width': '16.769422144', 'shell_depth': '9.445517349', 'ground_storey_height': '4.011173336', 'upper_storey_height': '3.257965285', 'storeys': '2', 'door_width': '2.277577767', 'door_height': '2.872456852', 'door_local_x': '0.000000000', 'door_local_z': '4.722758674', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=48
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
