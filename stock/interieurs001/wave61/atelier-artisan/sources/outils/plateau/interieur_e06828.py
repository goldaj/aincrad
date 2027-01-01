"""E06828 — Maison-atelier de bourses à coutures en deux arcs ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E06828', 'entrance_id': '106828', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+10', 'plan_x': '2334.210000000', 'plan_z': '2831.230000000', 'game_x': '5168.209960938', 'game_y': '0.579999983', 'game_z': '2613.229980469', 'angle_rad': '0.252723689', 'sx': '1.078333301', 'sy': '1.040691972', 'sz': '0.836206888', 'threshold_x': '5167.139436111', 'threshold_z': '2617.375361633', 'outward_x': '-0.250042054', 'outward_z': '0.968234977', 'shell_width': '17.943466127', 'shell_depth': '8.562758528', 'ground_storey_height': '3.737124871', 'upper_storey_height': '3.236552032', 'storeys': '3', 'door_width': '2.437033260', 'door_height': '2.853577387', 'door_local_x': '0.000000000', 'door_local_z': '4.281379264', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=137
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
