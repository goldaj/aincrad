"""E09995 — Maison-atelier de montage de porte-gobelets de plateau ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E09995', 'entrance_id': '109995', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+12', 'plan_x': '-2569.660000000', 'plan_z': '3353.930000000', 'game_x': '264.339996338', 'game_y': '-0.063720003', 'game_z': '3135.929931641', 'angle_rad': '0.567930143', 'sx': '1.020555591', 'sy': '1.006414890', 'sz': '1.149999984', 'threshold_x': '261.172910156', 'threshold_z': '3140.893610535', 'outward_x': '-0.537888279', 'outward_z': '0.843016132', 'shell_width': '16.982045035', 'shell_depth': '11.775999838', 'ground_storey_height': '3.614035871', 'upper_storey_height': '3.129950309', 'storeys': '3', 'door_width': '2.306455636', 'door_height': '2.759589629', 'door_local_x': '0.000000000', 'door_local_z': '5.887999919', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=323
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
