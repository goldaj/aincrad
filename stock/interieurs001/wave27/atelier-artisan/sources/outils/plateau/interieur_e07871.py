"""E07871 — Maison-atelier de montage des supports de pots étagés ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E07871', 'entrance_id': '107871', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+17_+10', 'plan_x': '1609.480000000', 'plan_z': '3019.490000000', 'game_x': '4443.479980469', 'game_y': '0.349999994', 'game_z': '2801.489990234', 'angle_rad': '-0.255341672', 'sx': '0.878888865', 'sy': '1.027866244', 'sz': '1.054310307', 'threshold_x': '4444.843403168', 'threshold_z': '2806.713037720', 'outward_x': '0.252576017', 'outward_z': '0.967577054', 'shell_width': '14.624710720', 'shell_depth': '10.796137548', 'ground_storey_height': '3.691067683', 'upper_storey_height': '3.196664020', 'storeys': '3', 'door_width': '1.986288836', 'door_height': '2.818409242', 'door_local_x': '0.000000000', 'door_local_z': '5.398068774', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=201
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
