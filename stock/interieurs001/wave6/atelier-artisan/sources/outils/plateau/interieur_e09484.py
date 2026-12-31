"""E09484 — Boîtes à puzzles de formes ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E09484', 'entrance_id': '109484', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+13_+11', 'plan_x': '513.510000000', 'plan_z': '3276.290000000', 'game_x': '3347.510009766', 'game_y': '0.026839999', 'game_z': '3058.290039062', 'angle_rad': '-2.868623165', 'sx': '0.861666674', 'sy': '1.019843459', 'sz': '1.150862111', 'threshold_x': '3349.098558350', 'threshold_z': '3052.615794067', 'outward_x': '0.269592163', 'outward_z': '-0.962974592', 'shell_width': '14.338133461', 'shell_depth': '11.784828021', 'ground_storey_height': '3.662257862', 'upper_storey_height': '3.171713158', 'storeys': '3', 'door_width': '1.947366684', 'door_height': '2.796410765', 'door_local_x': '0.000000000', 'door_local_z': '5.892414010', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=350
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
