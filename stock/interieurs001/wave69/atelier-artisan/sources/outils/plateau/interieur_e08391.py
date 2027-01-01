"""E08391 — Maison-atelier de plateaux avec coupe et deux fruits ronds ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E08391', 'entrance_id': '108391', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+20_+11', 'plan_x': '2447.810000000', 'plan_z': '3112.720000000', 'game_x': '5281.810058594', 'game_y': '0.231119990', 'game_z': '2894.719970703', 'angle_rad': '-2.565633988', 'sx': '1.232777765', 'sy': '1.077287912', 'sz': '1.238793135', 'threshold_x': '5285.264497375', 'threshold_z': '2889.400601196', 'outward_x': '0.544639046', 'outward_z': '-0.838670561', 'shell_width': '20.513422006', 'shell_depth': '12.685241700', 'ground_storey_height': '3.868540893', 'upper_storey_height': '3.350365407', 'storeys': '3', 'door_width': '2.786077748', 'door_height': '2.953923456', 'door_local_x': '0.000000000', 'door_local_z': '6.342620850', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=269
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
