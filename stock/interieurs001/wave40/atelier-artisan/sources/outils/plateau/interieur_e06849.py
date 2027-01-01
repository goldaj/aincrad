"""E06849 — Maison-atelier de fabrication des petits étuis à cartes pliées ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E06849', 'entrance_id': '106849', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+10', 'plan_x': '-1113.800000000', 'plan_z': '2835.600000000', 'game_x': '1720.199951172', 'game_y': '0.569999993', 'game_z': '2617.600097656', 'angle_rad': '-0.350287575', 'sx': '0.793888905', 'sy': '1.032399297', 'sz': '1.208620639', 'threshold_x': '1722.323521729', 'threshold_z': '2623.412454834', 'outward_x': '0.343167933', 'outward_z': '0.939274065', 'shell_width': '13.210311382', 'shell_depth': '12.376275348', 'ground_storey_height': '3.707345875', 'upper_storey_height': '3.210761813', 'storeys': '3', 'door_width': '1.794188926', 'door_height': '2.830838872', 'door_local_x': '0.000000000', 'door_local_z': '6.188137674', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=202
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
