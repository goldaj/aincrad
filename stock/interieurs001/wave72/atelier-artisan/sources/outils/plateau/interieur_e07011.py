"""E07011 — Maison-atelier de bourses à cordon en trois arcs courbes ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E07011', 'entrance_id': '107011', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+10', 'plan_x': '-2438.190000000', 'plan_z': '2864.860000000', 'game_x': '395.809997559', 'game_y': '0.539999962', 'game_z': '2646.860107422', 'angle_rad': '-2.828131496', 'sx': '1.087777736', 'sy': '1.140831947', 'sz': '1.179310300', 'threshold_x': '397.671853943', 'threshold_z': '2641.116261597', 'outward_x': '0.308352979', 'outward_z': '-0.951272012', 'shell_width': '18.100621530', 'shell_depth': '12.076137472', 'ground_storey_height': '4.096727523', 'upper_storey_height': '3.547987356', 'storeys': '3', 'door_width': '2.458377684', 'door_height': '3.128161200', 'door_local_x': '0.000000000', 'door_local_z': '6.038068736', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=126
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
