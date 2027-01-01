"""E07933 — Maison-atelier de petits treillis à nervures en deux U ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E07933', 'entrance_id': '107933', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+10', 'plan_x': '830.310000000', 'plan_z': '3030.120000000', 'game_x': '3664.310058594', 'game_y': '0.329999983', 'game_z': '2812.120117188', 'angle_rad': '3.005806038', 'sx': '1.425000022', 'sy': '1.004203677', 'sz': '1.249137907', 'threshold_x': '3663.444289856', 'threshold_z': '2805.783401489', 'outward_x': '-0.135369728', 'outward_z': '-0.990795154', 'shell_width': '23.712000362', 'shell_depth': '12.791172166', 'ground_storey_height': '3.606095405', 'upper_storey_height': '3.123073436', 'storeys': '3', 'door_width': '3.220500049', 'door_height': '2.753526483', 'door_local_x': '0.000000000', 'door_local_z': '6.395586083', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=263
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
