"""E09997 — Maison-atelier de montage des plateaux à deux anses hautes ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E09997', 'entrance_id': '109997', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+09_+12', 'plan_x': '-498.050000000', 'plan_z': '3354.160000000', 'game_x': '2335.949951172', 'game_y': '-0.064640000', 'game_z': '3136.159912109', 'angle_rad': '-2.828480565', 'sx': '1.164999967', 'sy': '1.167082548', 'sz': '1.027586192', 'threshold_x': '2337.570523376', 'threshold_z': '3131.154474487', 'outward_x': '0.308020901', 'outward_z': '-0.951379590', 'shell_width': '19.385599452', 'shell_depth': '10.522482608', 'ground_storey_height': '4.190993430', 'upper_storey_height': '3.629626725', 'storeys': '3', 'door_width': '2.632899926', 'door_height': '3.200140347', 'door_local_x': '0.000000000', 'door_local_z': '5.261241304', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=325
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
