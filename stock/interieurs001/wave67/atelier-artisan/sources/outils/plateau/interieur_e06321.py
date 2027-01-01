"""E06321 — Maison-atelier de plaques en relief à quatre diagonales ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E06321', 'entrance_id': '106321', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+09', 'plan_x': '1406.430000000', 'plan_z': '2747.280000000', 'game_x': '4240.430175781', 'game_y': '0.680000007', 'game_z': '2529.280029297', 'angle_rad': '-0.106465088', 'sx': '1.404999967', 'sy': '1.100545526', 'sz': '1.203448284', 'threshold_x': '4241.084938354', 'threshold_z': '2535.406796875', 'outward_x': '0.106264075', 'outward_z': '0.994337944', 'shell_width': '23.379199447', 'shell_depth': '12.323310429', 'ground_storey_height': '3.952058982', 'upper_storey_height': '3.422696584', 'storeys': '3', 'door_width': '3.175299925', 'door_height': '3.017695831', 'door_local_x': '0.000000000', 'door_local_z': '6.161655215', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=60
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
