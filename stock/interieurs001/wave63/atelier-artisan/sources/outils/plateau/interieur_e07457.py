"""E07457 — Maison-atelier de gâteaux à trois couronnes de sucre ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E07457', 'entrance_id': '107457', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+09_+10', 'plan_x': '-439.440000000', 'plan_z': '2940.780000000', 'game_x': '2394.560058594', 'game_y': '0.448879987', 'game_z': '2722.780029297', 'angle_rad': '-2.834065634', 'sx': '0.732777768', 'sy': '1.063035369', 'sz': '1.150862091', 'threshold_x': '2396.343707581', 'threshold_z': '2717.164057617', 'outward_x': '0.302702604', 'outward_z': '-0.953085061', 'shell_width': '12.193422059', 'shell_depth': '11.784827808', 'ground_storey_height': '3.817360010', 'upper_storey_height': '3.306039997', 'storeys': '3', 'door_width': '1.656077756', 'door_height': '2.914842982', 'door_local_x': '0.000000000', 'door_local_z': '5.892413904', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=294
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
