"""E05950 — Maison-atelier de montage de dessous-de-plat à trois tiges ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E05950', 'entrance_id': '105950', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+20_+09', 'plan_x': '2295.260000000', 'plan_z': '2687.010000000', 'game_x': '5129.259765625', 'game_y': '0.759999990', 'game_z': '2469.010009766', 'angle_rad': '-2.891137915', 'sx': '1.390000020', 'sy': '1.083856106', 'sz': '1.160344788', 'threshold_x': '5130.732201538', 'threshold_z': '2463.254403687', 'outward_x': '0.247844536', 'outward_z': '-0.968799817', 'shell_width': '23.129600330', 'shell_depth': '11.881930627', 'ground_storey_height': '4.050370267', 'upper_storey_height': '3.370792489', 'storeys': '3', 'door_width': '3.141400045', 'door_height': '2.971933442', 'door_local_x': '0.000000000', 'door_local_z': '5.940965313', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=77
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
