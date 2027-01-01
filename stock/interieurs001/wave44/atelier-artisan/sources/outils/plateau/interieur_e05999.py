"""E05999 — Maison-atelier de glaçage de vases à épaule creusée ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E05999', 'entrance_id': '105999', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+09', 'plan_x': '-2307.620000000', 'plan_z': '2694.520000000', 'game_x': '526.380004883', 'game_y': '0.750000000', 'game_z': '2476.520019531', 'angle_rad': '0.290771846', 'sx': '0.974444417', 'sy': '0.987818897', 'sz': '0.967241392', 'threshold_x': '524.960228119', 'threshold_z': '2481.264413147', 'outward_x': '-0.286691757', 'outward_z': '0.958022879', 'shell_width': '16.214755107', 'shell_depth': '9.904551851', 'ground_storey_height': '3.547257658', 'upper_storey_height': '3.072116769', 'storeys': '3', 'door_width': '2.202244384', 'door_height': '2.708599415', 'door_local_x': '0.000000000', 'door_local_z': '4.952275925', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=148
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
