"""E06640 — Maison-atelier de compotiers à pied haut et bande bronze ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E06640', 'entrance_id': '106640', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+12_+10', 'plan_x': '424.410000000', 'plan_z': '2800.800000000', 'game_x': '3258.409912109', 'game_y': '0.620000005', 'game_z': '2582.800048828', 'angle_rad': '-2.420771710', 'sx': '0.796666658', 'sy': '1.074229240', 'sz': '0.827586180', 'threshold_x': '3261.206498413', 'threshold_z': '2579.616761475', 'outward_x': '0.660001640', 'outward_z': '-0.751264158', 'shell_width': '13.256533194', 'shell_depth': '8.474482481', 'ground_storey_height': '3.857557202', 'upper_storey_height': '3.340852938', 'storeys': '3', 'door_width': '1.800466648', 'door_height': '2.945536577', 'door_local_x': '0.000000000', 'door_local_z': '4.237241240', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=132
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
