"""E09006 — Maison-atelier de montage des petites housses à double lanière inclinée ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E09006', 'entrance_id': '109006', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+11', 'plan_x': '-1562.240000000', 'plan_z': '3208.410000000', 'game_x': '1271.760009766', 'game_y': '0.109999999', 'game_z': '2990.409912109', 'angle_rad': '0.203854453', 'sx': '0.877777766', 'sy': '1.000966430', 'sz': '1.133620633', 'threshold_x': '1270.584988327', 'threshold_z': '2996.093866577', 'outward_x': '-0.202445466', 'outward_z': '0.979293538', 'shell_width': '14.606222023', 'shell_depth': '11.608275285', 'ground_storey_height': '4.034895678', 'upper_storey_height': '3.113005596', 'storeys': '2', 'door_width': '1.983777751', 'door_height': '2.744649950', 'door_local_x': '0.000000000', 'door_local_z': '5.804137642', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=313
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
