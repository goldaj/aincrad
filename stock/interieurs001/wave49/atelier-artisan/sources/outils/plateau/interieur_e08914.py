"""E08914 — Maison-atelier de montage des broches à deux feuilles en éventail ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E08914', 'entrance_id': '108914', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+11', 'plan_x': '1828.770000000', 'plan_z': '3194.510000000', 'game_x': '4662.770019531', 'game_y': '0.129999995', 'game_z': '2976.510009766', 'angle_rad': '-2.728124171', 'sx': '0.851666679', 'sy': '1.063814640', 'sz': '0.888793116', 'threshold_x': '4664.598404083', 'threshold_z': '2972.342857361', 'outward_x': '0.401787941', 'outward_z': '-0.915732740', 'shell_width': '14.171733531', 'shell_depth': '9.101241505', 'ground_storey_height': '4.073346257', 'upper_storey_height': '3.308463531', 'storeys': '2', 'door_width': '1.924766694', 'door_height': '2.916979743', 'door_local_x': '0.000000000', 'door_local_z': '4.550620753', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=351
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
