"""E08734 — Maison-atelier de montage des petites boîtes de cuir à poignée oblique ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E08734', 'entrance_id': '108734', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+11', 'plan_x': '-1685.850000000', 'plan_z': '3167.230000000', 'game_x': '1148.150024414', 'game_y': '0.159999996', 'game_z': '2949.229980469', 'angle_rad': '0.629540266', 'sx': '0.787222193', 'sy': '0.971300662', 'sz': '1.108620676', 'threshold_x': '1144.808066406', 'threshold_z': '2953.817992859', 'outward_x': '-0.588773218', 'outward_z': '0.808298273', 'shell_width': '13.099377293', 'shell_depth': '11.352275722', 'ground_storey_height': '3.915312967', 'upper_storey_height': '3.020745057', 'storeys': '2', 'door_width': '1.779122156', 'door_height': '2.663306414', 'door_local_x': '0.000000000', 'door_local_z': '5.676137861', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=257
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
