"""E09996 — Maison-atelier de montage des plateaux de repas avec coupe et pain ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E09996', 'entrance_id': '109996', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+19_+12', 'plan_x': '2219.230000000', 'plan_z': '3354.030000000', 'game_x': '5053.229980469', 'game_y': '-0.064120002', 'game_z': '3136.030029297', 'angle_rad': '-0.508239854', 'sx': '0.809444460', 'sy': '0.969507873', 'sz': '0.993103435', 'threshold_x': '5055.704395599', 'threshold_z': '3140.472026367', 'outward_x': '0.486640334', 'outward_z': '0.873602419', 'shell_width': '13.469155806', 'shell_depth': '10.169379177', 'ground_storey_height': '3.908086236', 'upper_storey_height': '3.015169485', 'storeys': '2', 'door_width': '1.829344479', 'door_height': '2.658390588', 'door_local_x': '0.000000000', 'door_local_z': '5.084689588', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=324
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
