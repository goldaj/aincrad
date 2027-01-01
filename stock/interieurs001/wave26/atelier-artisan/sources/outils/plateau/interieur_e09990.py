"""E09990 — Maison-atelier de montage des petits plateaux servis à deux godets ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E09990', 'entrance_id': '109990', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+12', 'plan_x': '1219.880000000', 'plan_z': '3352.720000000', 'game_x': '4053.879882812', 'game_y': '-0.059999999', 'game_z': '3134.719970703', 'angle_rad': '-2.841221481', 'sx': '0.790555549', 'sy': '1.113905907', 'sz': '0.824999977', 'threshold_x': '4055.129657822', 'threshold_z': '3130.685093079', 'outward_x': '0.295874781', 'outward_z': '-0.955226734', 'shell_width': '13.154844332', 'shell_depth': '8.447999768', 'ground_storey_height': '4.162666373', 'upper_storey_height': '3.464247370', 'storeys': '3', 'door_width': '1.786655540', 'door_height': '3.054329996', 'door_local_x': '0.000000000', 'door_local_z': '4.223999884', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=415
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
