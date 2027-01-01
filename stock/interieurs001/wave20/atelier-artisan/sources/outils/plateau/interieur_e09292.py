"""E09292 — Atelier des repose-gobelets à tablettes basses ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E09292', 'entrance_id': '109292', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+11', 'plan_x': '-1384.420000000', 'plan_z': '3250.060000000', 'game_x': '1449.579956055', 'game_y': '0.059999999', 'game_z': '3032.060058594', 'angle_rad': '-0.333183339', 'sx': '1.407777821', 'sy': '1.031794667', 'sz': '0.831034464', 'threshold_x': '1450.971532593', 'threshold_z': '3036.080961304', 'outward_x': '0.327052955', 'outward_z': '0.945006013', 'shell_width': '23.425422933', 'shell_depth': '8.509792915', 'ground_storey_height': '4.159164304', 'upper_storey_height': '3.208881415', 'storeys': '2', 'door_width': '3.181577874', 'door_height': '2.829180978', 'door_local_x': '0.000000000', 'door_local_z': '4.254896458', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=385
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
