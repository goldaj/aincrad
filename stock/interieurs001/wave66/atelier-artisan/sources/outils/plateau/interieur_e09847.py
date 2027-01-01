"""E09847 — Maison-atelier de maquettes de passerelles à deux arches ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E09847', 'entrance_id': '109847', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+14_+12', 'plan_x': '964.610000000', 'plan_z': '3329.900000000', 'game_x': '3798.610107422', 'game_y': '-0.039999999', 'game_z': '3111.899902344', 'angle_rad': '-0.607723657', 'sx': '0.697777789', 'sy': '1.045535445', 'sz': '0.909482793', 'threshold_x': '3801.268999329', 'threshold_z': '3115.722698364', 'outward_x': '0.571000178', 'outward_z': '0.820949936', 'shell_width': '11.611022408', 'shell_depth': '9.313103798', 'ground_storey_height': '3.754517784', 'upper_storey_height': '3.251615235', 'storeys': '3', 'door_width': '1.576977803', 'door_height': '2.866858191', 'door_local_x': '0.000000000', 'door_local_z': '4.656551899', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=369
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
