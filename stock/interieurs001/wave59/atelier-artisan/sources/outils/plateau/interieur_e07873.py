"""E07873 — Maison-atelier de jardinières à deux rangs de semis ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E07873', 'entrance_id': '107873', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+09_+10', 'plan_x': '-383.220000000', 'plan_z': '3019.600000000', 'game_x': '2450.780029297', 'game_y': '0.349999994', 'game_z': '2801.600097656', 'angle_rad': '0.401774811', 'sx': '1.315555554', 'sy': '1.021017909', 'sz': '1.175862044', 'threshold_x': '2448.425731964', 'threshold_z': '2807.141096191', 'outward_x': '-0.391052437', 'outward_z': '0.920368400', 'shell_width': '21.890844420', 'shell_depth': '12.040827330', 'ground_storey_height': '3.815543926', 'upper_storey_height': '3.175365697', 'storeys': '3', 'door_width': '2.973155552', 'door_height': '2.799631107', 'door_local_x': '0.000000000', 'door_local_z': '6.020413665', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=181
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
