"""E06491 — Maison-atelier de cadres à tissage à deux bandes en V ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E06491', 'entrance_id': '106491', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+09', 'plan_x': '-1473.930000000', 'plan_z': '2775.900000000', 'game_x': '1360.069946289', 'game_y': '0.648399949', 'game_z': '2557.899902344', 'angle_rad': '-2.796715596', 'sx': '1.009444445', 'sy': '0.969285548', 'sz': '0.936206918', 'threshold_x': '1361.690496674', 'threshold_z': '2553.388771362', 'outward_x': '0.338080976', 'outward_z': '-0.941117024', 'shell_width': '16.797155568', 'shell_depth': '9.586758843', 'ground_storey_height': '3.622220092', 'upper_storey_height': '3.014478053', 'storeys': '3', 'door_width': '2.281344446', 'door_height': '2.657780972', 'door_local_x': '0.000000000', 'door_local_z': '4.793379422', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=199
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
