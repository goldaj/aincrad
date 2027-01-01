"""E08681 — Maison-atelier de montage des petites housses à ceinture extérieure ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E08681', 'entrance_id': '108681', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+17_+11', 'plan_x': '1760.940000000', 'plan_z': '3159.820000000', 'game_x': '4594.939941406', 'game_y': '0.170000002', 'game_z': '2941.820068359', 'angle_rad': '-2.738421585', 'sx': '1.017222225', 'sy': '1.059412718', 'sz': '1.095689607', 'threshold_x': '4597.140925598', 'threshold_z': '2936.659933472', 'outward_x': '0.392337127', 'outward_z': '-0.919821493', 'shell_width': '16.926577824', 'shell_depth': '11.219861581', 'ground_storey_height': '3.959025326', 'upper_storey_height': '3.294773552', 'storeys': '3', 'door_width': '2.298922228', 'door_height': '2.904909672', 'door_local_x': '0.000000000', 'door_local_z': '5.609930790', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=279
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
