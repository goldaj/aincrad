"""E08335 — Maison-atelier de préparation des gâteaux individuels à trois portions ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E08335', 'entrance_id': '108335', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+11', 'plan_x': '928.380000000', 'plan_z': '3103.990000000', 'game_x': '3762.379882812', 'game_y': '0.246040002', 'game_z': '2885.989990234', 'angle_rad': '2.958856678', 'sx': '0.827777763', 'sy': '1.012585878', 'sz': '0.940517227', 'threshold_x': '3761.504816360', 'threshold_z': '2881.254718323', 'outward_x': '-0.181720672', 'outward_z': '-0.983350191', 'shell_width': '13.774221975', 'shell_depth': '9.630896401', 'ground_storey_height': '4.081733676', 'upper_storey_height': '3.149142082', 'storeys': '2', 'door_width': '1.870777744', 'door_height': '2.776510478', 'door_local_x': '0.000000000', 'door_local_z': '4.815448201', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=288
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
