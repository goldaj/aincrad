"""E08853 — Maison-atelier de maquettes de porches à deux cintres croisés ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E08853', 'entrance_id': '108853', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+01_+11', 'plan_x': '-2570.300000000', 'plan_z': '3185.710000000', 'game_x': '263.700012207', 'game_y': '0.140000001', 'game_z': '2967.709960938', 'angle_rad': '0.585208870', 'sx': '1.435000037', 'sy': '1.118446350', 'sz': '1.056896556', 'threshold_x': '260.710947571', 'threshold_z': '2972.220811462', 'outward_x': '-0.552373508', 'outward_z': '0.833596730', 'shell_width': '23.878400618', 'shell_depth': '10.822620728', 'ground_storey_height': '4.016340843', 'upper_storey_height': '3.478368149', 'storeys': '3', 'door_width': '3.243100084', 'door_height': '3.066779892', 'door_local_x': '0.000000000', 'door_local_z': '5.411310364', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=301
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
