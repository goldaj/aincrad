"""E09846 — Maison-atelier de fabrication des petites cages à oiseau décoratives ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E09846', 'entrance_id': '109846', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+12', 'plan_x': '1801.220000000', 'plan_z': '3329.820000000', 'game_x': '4635.220214844', 'game_y': '-0.039999999', 'game_z': '3111.820068359', 'angle_rad': '-2.754653154', 'sx': '1.409444458', 'sy': '1.009003043', 'sz': '0.926724141', 'threshold_x': '4637.010703735', 'threshold_z': '3107.426033936', 'outward_x': '0.377355955', 'outward_z': '-0.926068293', 'shell_width': '23.453155777', 'shell_depth': '9.489655207', 'ground_storey_height': '3.863472652', 'upper_storey_height': '3.137999464', 'storeys': '2', 'door_width': '3.185344475', 'door_height': '2.766686344', 'door_local_x': '0.000000000', 'door_local_z': '4.744827604', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=368
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
