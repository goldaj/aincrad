"""E08293 — Atelier des galettes de riz fictives ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E08293', 'entrance_id': '108293', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+11', 'plan_x': '-719.300000000', 'plan_z': '3096.610000000', 'game_x': '2114.699951172', 'game_y': '0.250000000', 'game_z': '2878.610107422', 'angle_rad': '-2.785720019', 'sx': '1.277222204', 'sy': '0.982256770', 'sz': '1.101724088', 'threshold_x': '2116.665263214', 'threshold_z': '2873.322718506', 'outward_x': '0.348408456', 'outward_z': '-0.937342812', 'shell_width': '21.252977481', 'shell_depth': '11.281654661', 'ground_storey_height': '3.959477040', 'upper_storey_height': '3.054818555', 'storeys': '2', 'door_width': '2.886522182', 'door_height': '2.693348064', 'door_local_x': '0.000000000', 'door_local_z': '5.640827331', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=257
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
