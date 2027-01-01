"""E09286 — Maison-atelier de finition des petits protège-clefs décoratifs ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E09286', 'entrance_id': '109286', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+11', 'plan_x': '-823.570000000', 'plan_z': '3248.870000000', 'game_x': '2010.430053711', 'game_y': '0.059999999', 'game_z': '3030.870117188', 'angle_rad': '0.327249227', 'sx': '1.195555593', 'sy': '0.976198614', 'sz': '0.875862044', 'threshold_x': '2008.988586121', 'threshold_z': '3035.116543579', 'outward_x': '-0.321439458', 'outward_z': '0.946930132', 'shell_width': '19.894045068', 'shell_depth': '8.968827329', 'ground_storey_height': '3.648054219', 'upper_storey_height': '3.035977688', 'storeys': '3', 'door_width': '2.701955640', 'door_height': '2.676736599', 'door_local_x': '0.000000000', 'door_local_z': '4.484413664', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=324
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
