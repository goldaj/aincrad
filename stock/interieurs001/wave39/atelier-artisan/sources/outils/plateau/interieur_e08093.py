"""E08093 — Maison-atelier de préparation des petites galettes à lisière de fruits ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E08093', 'entrance_id': '108093', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+11', 'plan_x': '-757.180000000', 'plan_z': '3060.910000000', 'game_x': '2076.820068359', 'game_y': '0.299999982', 'game_z': '2842.909912109', 'angle_rad': '-2.835112837', 'sx': '0.948333322', 'sy': '1.018739104', 'sz': '0.989655148', 'threshold_x': '2078.348814850', 'threshold_z': '2838.078993835', 'outward_x': '0.301704364', 'outward_z': '-0.953401530', 'shell_width': '15.780266472', 'shell_depth': '10.134068719', 'ground_storey_height': '3.900752030', 'upper_storey_height': '3.168278614', 'storeys': '2', 'door_width': '2.143233307', 'door_height': '2.793382624', 'door_local_x': '0.000000000', 'door_local_z': '5.067034360', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=251
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
