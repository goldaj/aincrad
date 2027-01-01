"""E09819 — Maison-atelier de montage de plateaux de toilette à trois accessoires ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E09819', 'entrance_id': '109819', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+01_+12', 'plan_x': '-2522.770000000', 'plan_z': '3325.350000000', 'game_x': '311.230010986', 'game_y': '-0.029999999', 'game_z': '3107.350097656', 'angle_rad': '0.560250710', 'sx': '0.893888867', 'sy': '1.072483063', 'sz': '0.830172431', 'threshold_x': '308.971310425', 'threshold_z': '3110.950774841', 'outward_x': '-0.531398596', 'outward_z': '0.847121911', 'shell_width': '14.874310743', 'shell_depth': '8.500965690', 'ground_storey_height': '4.007869205', 'upper_storey_height': '3.335422325', 'storeys': '3', 'door_width': '2.020188839', 'door_height': '2.940748558', 'door_local_x': '0.000000000', 'door_local_z': '4.250482845', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=341
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
