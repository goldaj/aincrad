"""E09886 — Maison-atelier de fabrication des petites maquettes de puits à toit ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E09886', 'entrance_id': '109886', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+12', 'plan_x': '1915.240000000', 'plan_z': '3337.530000000', 'game_x': '4749.240234375', 'game_y': '-0.049999997', 'game_z': '3119.530029297', 'angle_rad': '-2.689901446', 'sx': '1.441666649', 'sy': '0.980011165', 'sz': '1.168965476', 'threshold_x': '4751.852658691', 'threshold_z': '3114.145170898', 'outward_x': '0.436487755', 'outward_z': '-0.899710198', 'shell_width': '23.989333035', 'shell_depth': '11.970206478', 'ground_storey_height': '3.519220094', 'upper_storey_height': '3.047834724', 'storeys': '3', 'door_width': '3.258166626', 'door_height': '2.687190615', 'door_local_x': '0.000000000', 'door_local_z': '5.985103239', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=408
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
