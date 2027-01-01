"""E09572 — Maison-atelier de montage des petites broches à trois étoiles ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E09572', 'entrance_id': '109572', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+11', 'plan_x': '-2001.880000000', 'plan_z': '3288.180000000', 'game_x': '832.119995117', 'game_y': '0.010000000', 'game_z': '3070.179931641', 'angle_rad': '2.609965402', 'sx': '1.173888926', 'sy': '1.105662823', 'sz': '0.923275878', 'threshold_x': '829.723617859', 'threshold_z': '3066.105187988', 'outward_x': '-0.506936675', 'outward_z': '-0.861983299', 'shell_width': '19.533511736', 'shell_depth': '9.454344990', 'ground_storey_height': '3.970435196', 'upper_storey_height': '3.438611379', 'storeys': '3', 'door_width': '2.652988974', 'door_height': '3.031727460', 'door_local_x': '0.000000000', 'door_local_z': '4.727172495', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=341
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
