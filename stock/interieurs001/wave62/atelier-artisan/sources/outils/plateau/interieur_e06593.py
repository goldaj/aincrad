"""E06593 — Maison-atelier de cadres à tissage à deux bandes transversales ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E06593', 'entrance_id': '106593', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+10', 'plan_x': '1234.230000000', 'plan_z': '2793.290000000', 'game_x': '4068.229980469', 'game_y': '0.628839970', 'game_z': '2575.290039062', 'angle_rad': '2.948384699', 'sx': '0.726111096', 'sy': '1.020207882', 'sz': '1.172413834', 'threshold_x': '4067.077401962', 'threshold_z': '2569.398971558', 'outward_x': '-0.192008142', 'outward_z': '-0.981393333', 'shell_width': '12.082488645', 'shell_depth': '12.005517658', 'ground_storey_height': '3.812516855', 'upper_storey_height': '3.172846513', 'storeys': '3', 'door_width': '1.641011078', 'door_height': '2.797410012', 'door_local_x': '0.000000000', 'door_local_z': '6.002758829', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=204
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
