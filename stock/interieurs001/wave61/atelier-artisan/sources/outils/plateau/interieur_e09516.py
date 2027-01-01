"""E09516 — Maison-atelier de maquettes de porches à piliers inclinés ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E09516', 'entrance_id': '109516', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+11', 'plan_x': '1048.660000000', 'plan_z': '3280.980000000', 'game_x': '3882.659912109', 'game_y': '0.020000000', 'game_z': '3062.979980469', 'angle_rad': '-0.497418862', 'sx': '0.844999990', 'sy': '1.020043254', 'sz': '1.144827616', 'threshold_x': '3885.456786499', 'threshold_z': '3068.131182251', 'outward_x': '0.477158782', 'outward_z': '0.878817101', 'shell_width': '14.060799827', 'shell_depth': '11.723034787', 'ground_storey_height': '3.662975325', 'upper_storey_height': '3.172334520', 'storeys': '3', 'door_width': '1.909699977', 'door_height': '2.796958602', 'door_local_x': '0.000000000', 'door_local_z': '5.861517393', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=285
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
