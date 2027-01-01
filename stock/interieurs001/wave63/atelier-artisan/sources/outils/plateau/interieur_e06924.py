"""E06924 — Maison-atelier de paquets à deux liens et cachet ovale ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E06924', 'entrance_id': '106924', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+10', 'plan_x': '1086.040000000', 'plan_z': '2848.790000000', 'game_x': '3920.040039062', 'game_y': '0.560000002', 'game_z': '2630.790039062', 'angle_rad': '3.066194428', 'sx': '0.711111107', 'sy': '1.070510268', 'sz': '0.985344839', 'threshold_x': '3919.660017929', 'threshold_z': '2625.759406738', 'outward_x': '-0.075326807', 'outward_z': '-0.997158900', 'shell_width': '11.832888820', 'shell_depth': '10.089931148', 'ground_storey_height': '4.000496872', 'upper_storey_height': '3.329286934', 'storeys': '3', 'door_width': '1.607111102', 'door_height': '2.935339155', 'door_local_x': '0.000000000', 'door_local_z': '5.044965574', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=180
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
