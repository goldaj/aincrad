"""E09388 — Atelier des petits motifs de soleil en argile ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E09388', 'entrance_id': '109388', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+00_+11', 'plan_x': '-2624.520000000', 'plan_z': '3263.210000000', 'game_x': '209.479995728', 'game_y': '0.049159996', 'game_z': '3045.209960938', 'angle_rad': '-2.578898514', 'sx': '1.358333380', 'sy': '1.077000380', 'sz': '0.961206891', 'threshold_x': '212.105388794', 'threshold_z': '3041.047355347', 'outward_x': '0.533466891', 'outward_z': '-0.845820948', 'shell_width': '22.602667442', 'shell_depth': '9.842758568', 'ground_storey_height': '4.123834453', 'upper_storey_height': '3.349471180', 'storeys': '2', 'door_width': '3.069833439', 'door_height': '2.953135041', 'door_local_x': '0.000000000', 'door_local_z': '4.921379284', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=351
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
