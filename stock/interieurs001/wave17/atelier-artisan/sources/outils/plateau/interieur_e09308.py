"""E09308 — Atelier des médaillons à motifs de vagues ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E09308', 'entrance_id': '109308', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+11', 'plan_x': '1001.040000000', 'plan_z': '3252.390000000', 'game_x': '3835.040039062', 'game_y': '0.059999999', 'game_z': '3034.389892578', 'angle_rad': '2.532996336', 'sx': '0.729999989', 'sy': '1.039490223', 'sz': '1.049999997', 'threshold_x': '3831.966492004', 'threshold_z': '3029.979146118', 'outward_x': '-0.571716371', 'outward_z': '-0.820451334', 'shell_width': '12.147199820', 'shell_depth': '10.751999973', 'ground_storey_height': '3.732809391', 'upper_storey_height': '3.232814593', 'storeys': '3', 'door_width': '1.649799976', 'door_height': '2.850282191', 'door_local_x': '0.000000000', 'door_local_z': '5.375999986', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=368
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
