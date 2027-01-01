"""E05485 — Maison-atelier de montage de petits bancs à deux pieds centraux ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E05485', 'entrance_id': '105485', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+17_+09', 'plan_x': '1586.250000000', 'plan_z': '2611.320000000', 'game_x': '4420.250000000', 'game_y': '0.856719971', 'game_z': '2393.320068359', 'angle_rad': '-2.862689033', 'sx': '0.869999985', 'sy': '1.087714553', 'sz': '0.827586202', 'threshold_x': '4421.416520157', 'threshold_z': '2389.246563110', 'outward_x': '0.275301801', 'outward_z': '-0.961357851', 'shell_width': '14.476799749', 'shell_depth': '8.474482708', 'ground_storey_height': '4.064789284', 'upper_storey_height': '3.382792259', 'storeys': '3', 'door_width': '1.966199966', 'door_height': '2.982513304', 'door_local_x': '0.000000000', 'door_local_z': '4.237241354', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=53
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
