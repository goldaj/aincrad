"""E08118 — Atelier des dossiers de plantes séchées ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E08118', 'entrance_id': '108118', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+11', 'plan_x': '-691.700000000', 'plan_z': '3063.890000000', 'game_x': '2142.300048828', 'game_y': '0.296439976', 'game_z': '2845.889892578', 'angle_rad': '-2.730218559', 'sx': '1.033333357', 'sy': '0.997408986', 'sz': '0.923275839', 'threshold_x': '2144.190299377', 'threshold_z': '2841.557097778', 'outward_x': '0.399869162', 'outward_z': '-0.916572230', 'shell_width': '17.194667065', 'shell_depth': '9.454344592', 'ground_storey_height': '3.581695669', 'upper_storey_height': '3.101941947', 'storeys': '3', 'door_width': '2.335333387', 'door_height': '2.734895440', 'door_local_x': '0.000000000', 'door_local_z': '4.727172296', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=221
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
