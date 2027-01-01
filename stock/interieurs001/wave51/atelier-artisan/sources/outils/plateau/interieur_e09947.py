"""E09947 — Maison-atelier de maquettes de passerelles voûtées ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E09947', 'entrance_id': '109947', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+12', 'plan_x': '2424.620000000', 'plan_z': '3346.400000000', 'game_x': '5258.620117188', 'game_y': '-0.059999999', 'game_z': '3128.399902344', 'angle_rad': '2.867052350', 'sx': '1.216111083', 'sy': '1.041516066', 'sz': '0.902586225', 'threshold_x': '5257.367277985', 'threshold_z': '3123.951726685', 'outward_x': '-0.271104485', 'outward_z': '-0.962549925', 'shell_width': '20.236088418', 'shell_depth': '9.242482948', 'ground_storey_height': '3.892145537', 'upper_storey_height': '3.239114964', 'storeys': '3', 'door_width': '2.748411047', 'door_height': '2.855837052', 'door_local_x': '0.000000000', 'door_local_z': '4.621241474', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=372
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
