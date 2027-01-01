"""E08428 — Maison-atelier de gâteaux à deux rangées de fruits ovalisés ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E08428', 'entrance_id': '108428', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+11', 'plan_x': '2145.290000000', 'plan_z': '3118.720000000', 'game_x': '4979.290039062', 'game_y': '0.219999999', 'game_z': '2900.719970703', 'angle_rad': '2.668782955', 'sx': '0.696111082', 'sy': '1.071287394', 'sz': '1.053448275', 'threshold_x': '4976.833824921', 'threshold_z': '2895.918041077', 'outward_x': '-0.455389533', 'outward_z': '-0.890292297', 'shell_width': '11.583288404', 'shell_depth': '10.787310332', 'ground_storey_height': '3.846993030', 'upper_storey_height': '3.331703794', 'storeys': '3', 'door_width': '1.573211045', 'door_height': '2.937470033', 'door_local_x': '0.000000000', 'door_local_z': '5.393655166', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=295
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
