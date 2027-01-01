"""E06380 — Maison-atelier de montage des petites tasses à hanse en arc ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E06380', 'entrance_id': '106380', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+09', 'plan_x': '-1420.110000000', 'plan_z': '2758.050000000', 'game_x': '1413.890014648', 'game_y': '0.669999957', 'game_z': '2540.050048828', 'angle_rad': '0.401076662', 'sx': '1.152222256', 'sy': '1.010617971', 'sz': '1.262931082', 'threshold_x': '1411.365544128', 'threshold_z': '2546.003105469', 'outward_x': '-0.390409788', 'outward_z': '0.920641188', 'shell_width': '19.172978344', 'shell_depth': '12.932414279', 'ground_storey_height': '4.073801043', 'upper_storey_height': '3.143021891', 'storeys': '2', 'door_width': '2.604022299', 'door_height': '2.771114478', 'door_local_x': '0.000000000', 'door_local_z': '6.466207140', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=152
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
