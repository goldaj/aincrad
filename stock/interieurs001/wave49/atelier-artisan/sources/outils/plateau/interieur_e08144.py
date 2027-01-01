"""E08144 — Maison-atelier de fabrication des treillages décoratifs à forme trapèze ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E08144', 'entrance_id': '108144', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+19_+11', 'plan_x': '2083.590000000', 'plan_z': '3068.790000000', 'game_x': '4917.589843750', 'game_y': '0.289999992', 'game_z': '2850.790039062', 'angle_rad': '-2.695486491', 'sx': '1.351666704', 'sy': '0.951832891', 'sz': '0.940517234', 'threshold_x': '4919.667498016', 'threshold_z': '2846.445859680', 'outward_x': '0.431456051', 'outward_z': '-0.902133957', 'shell_width': '22.491733955', 'shell_depth': '9.630896481', 'ground_storey_height': '3.556999512', 'upper_storey_height': '2.960200289', 'storeys': '3', 'door_width': '3.054766751', 'door_height': '2.609925786', 'door_local_x': '0.000000000', 'door_local_z': '4.815448240', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=280
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
