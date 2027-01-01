"""E09441 — Maison-atelier de montage des petites broches à trois perles ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E09441', 'entrance_id': '109441', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+09_+11', 'plan_x': '-524.750000000', 'plan_z': '3270.720000000', 'game_x': '2309.250000000', 'game_y': '0.039120000', 'game_z': '3052.719970703', 'angle_rad': '0.343829869', 'sx': '1.286111079', 'sy': '0.970836282', 'sz': '1.062931008', 'threshold_x': '2307.415457916', 'threshold_z': '3057.843648071', 'outward_x': '-0.337095264', 'outward_z': '0.941470543', 'shell_width': '21.400888347', 'shell_depth': '10.884413522', 'ground_storey_height': '3.913441052', 'upper_storey_height': '3.019300836', 'storeys': '2', 'door_width': '2.906611038', 'door_height': '2.662033085', 'door_local_x': '0.000000000', 'door_local_z': '5.442206761', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=296
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
