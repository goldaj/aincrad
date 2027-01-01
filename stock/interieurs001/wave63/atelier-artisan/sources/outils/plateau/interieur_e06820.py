"""E06820 — Maison-atelier de cahiers à double dos et coins renforcés ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E06820', 'entrance_id': '106820', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+10', 'plan_x': '775.750000000', 'plan_z': '2829.820000000', 'game_x': '3609.750000000', 'game_y': '0.579999983', 'game_z': '2611.820068359', 'angle_rad': '-0.477347525', 'sx': '0.717777788', 'sy': '1.102626562', 'sz': '0.964655177', 'threshold_x': '3612.019115143', 'threshold_z': '2616.207001038', 'outward_x': '0.459424822', 'outward_z': '0.888216659', 'shell_width': '11.943822385', 'shell_depth': '9.878069013', 'ground_storey_height': '3.959531985', 'upper_storey_height': '3.429168608', 'storeys': '3', 'door_width': '1.622177800', 'door_height': '3.023402033', 'door_local_x': '0.000000000', 'door_local_z': '4.939034506', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=162
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
