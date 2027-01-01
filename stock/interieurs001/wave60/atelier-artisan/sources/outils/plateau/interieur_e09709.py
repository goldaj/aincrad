"""E09709 — Maison-atelier de plateaux à coupe et deux petites cuillères croisées ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E09709', 'entrance_id': '109709', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+12', 'plan_x': '2005.370000000', 'plan_z': '3307.900000000', 'game_x': '4839.370117188', 'game_y': '-0.010000000', 'game_z': '3089.899902344', 'angle_rad': '2.662674289', 'sx': '1.443333302', 'sy': '1.004659295', 'sz': '1.086206880', 'threshold_x': '4836.807325134', 'threshold_z': '3084.964212341', 'outward_x': '-0.460819500', 'outward_z': '-0.887493881', 'shell_width': '24.017066150', 'shell_depth': '11.122758454', 'ground_storey_height': '3.607731529', 'upper_storey_height': '3.124490408', 'storeys': '3', 'door_width': '3.261933263', 'door_height': '2.754775787', 'door_local_x': '0.000000000', 'door_local_z': '5.561379227', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=317
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
