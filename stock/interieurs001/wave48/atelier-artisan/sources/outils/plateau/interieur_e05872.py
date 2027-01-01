"""E05872 — Maison-atelier de montage de petits porte-cruches à crochet courbé ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E05872', 'entrance_id': '105872', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+09', 'plan_x': '1441.330000000', 'plan_z': '2674.750000000', 'game_x': '4275.330078125', 'game_y': '0.773000002', 'game_z': '2456.750000000', 'angle_rad': '2.994461403', 'sx': '0.844444454', 'sy': '1.075718522', 'sz': '0.854310355', 'threshold_x': '4274.688835297', 'threshold_z': '2452.423189697', 'outward_x': '-0.146600985', 'outward_z': '-0.989195709', 'shell_width': '14.051555710', 'shell_depth': '8.748138033', 'ground_storey_height': '4.118926221', 'upper_storey_height': '3.345484604', 'storeys': '2', 'door_width': '1.908444465', 'door_height': '2.949620188', 'door_local_x': '0.000000000', 'door_local_z': '4.374069016', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=85
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
