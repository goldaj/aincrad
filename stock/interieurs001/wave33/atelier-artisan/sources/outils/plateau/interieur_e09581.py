"""E09581 — Maison-atelier de montage des petites broches à deux feuilles ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E09581', 'entrance_id': '109581', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+11', 'plan_x': '-1024.610000000', 'plan_z': '3289.530000000', 'game_x': '1809.390014648', 'game_y': '0.010000000', 'game_z': '3071.530029297', 'angle_rad': '0.426907563', 'sx': '1.312777743', 'sy': '0.967454672', 'sz': '1.262068934', 'threshold_x': '1806.714458313', 'threshold_z': '3077.411879883', 'outward_x': '-0.414057895', 'outward_z': '0.910250548', 'shell_width': '21.844621652', 'shell_depth': '12.923585883', 'ground_storey_height': '3.615378109', 'upper_storey_height': '3.008784029', 'storeys': '3', 'door_width': '2.966877700', 'door_height': '2.652760710', 'door_local_x': '0.000000000', 'door_local_z': '6.461792942', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=350
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
