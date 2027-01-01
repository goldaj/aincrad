"""E05837 — Maison-atelier de montage des petites lanternes à cage à deux traverses ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E05837', 'entrance_id': '105837', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+09', 'plan_x': '2147.160000000', 'plan_z': '2668.700000000', 'game_x': '4981.160156250', 'game_y': '0.779999971', 'game_z': '2450.699951172', 'angle_rad': '-2.864085319', 'sx': '1.307777815', 'sy': '1.015501261', 'sz': '0.919827560', 'threshold_x': '4982.450371857', 'threshold_z': '2446.170614014', 'outward_x': '0.273959203', 'outward_z': '-0.961741314', 'shell_width': '21.761422848', 'shell_depth': '9.419034219', 'ground_storey_height': '3.888354327', 'upper_storey_height': '3.158208921', 'storeys': '2', 'door_width': '2.955577863', 'door_height': '2.784504457', 'door_local_x': '0.000000000', 'door_local_z': '4.709517109', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=72
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
