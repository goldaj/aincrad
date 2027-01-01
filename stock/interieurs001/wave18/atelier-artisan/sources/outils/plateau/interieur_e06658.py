"""E06658 — Atelier des jardinières à côtés tressés ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E06658', 'entrance_id': '106658', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+10', 'plan_x': '-1291.430000000', 'plan_z': '2803.880000000', 'game_x': '1542.569946289', 'game_y': '0.616479993', 'game_z': '2585.879882812', 'angle_rad': '-0.435983249', 'sx': '1.114999996', 'sy': '1.017233729', 'sz': '0.887931051', 'threshold_x': '1544.489817963', 'threshold_z': '2590.000816040', 'outward_x': '0.422301877', 'outward_z': '0.906455253', 'shell_width': '18.553599936', 'shell_depth': '9.092413961', 'ground_storey_height': '3.652886322', 'upper_storey_height': '3.163596898', 'storeys': '3', 'door_width': '2.519899991', 'door_height': '2.789254886', 'door_local_x': '0.000000000', 'door_local_z': '4.546206980', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=238
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
