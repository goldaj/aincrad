"""E08298 — Atelier des entonnoirs de jardinage ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E08298', 'entrance_id': '108298', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+09_+11', 'plan_x': '-314.260000000', 'plan_z': '3096.970000000', 'game_x': '2519.739990234', 'game_y': '0.250000000', 'game_z': '2878.969970703', 'angle_rad': '-2.771931930', 'sx': '0.731111119', 'sy': '1.016533017', 'sz': '1.086206903', 'threshold_x': '2521.749311676', 'threshold_z': '2873.784262695', 'outward_x': '0.361299094', 'outward_z': '-0.932449980', 'shell_width': '12.165689025', 'shell_depth': '11.122758686', 'ground_storey_height': '3.650370065', 'upper_storey_height': '3.161417683', 'storeys': '3', 'door_width': '1.652311130', 'door_height': '2.787333533', 'door_local_x': '0.000000000', 'door_local_z': '5.561379343', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=240
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
