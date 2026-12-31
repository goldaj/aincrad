"""E06919 — Atelier des feuillets de lettres ornementés ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E06919', 'entrance_id': '106919', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+10', 'plan_x': '1270.090000000', 'plan_z': '2848.100000000', 'game_x': '4104.089843750', 'game_y': '0.560000002', 'game_z': '2630.100097656', 'angle_rad': '-0.149749259', 'sx': '1.104444421', 'sy': '0.999556243', 'sz': '0.974137903', 'threshold_x': '4104.833942719', 'threshold_z': '2635.031865234', 'outward_x': '0.149190203', 'outward_z': '0.988808517', 'shell_width': '18.377955167', 'shell_depth': '9.975172123', 'ground_storey_height': '4.029211217', 'upper_storey_height': '3.108619917', 'storeys': '2', 'door_width': '2.496044392', 'door_height': '2.740783219', 'door_local_x': '0.000000000', 'door_local_z': '4.987586061', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=175
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
