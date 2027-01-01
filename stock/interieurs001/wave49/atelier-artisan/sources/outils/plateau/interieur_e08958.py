"""E08958 — Maison-atelier de montage des petites maquettes d’échelle en A ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E08958', 'entrance_id': '108958', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+01_+11', 'plan_x': '-2515.290000000', 'plan_z': '3201.780000000', 'game_x': '318.709991455', 'game_y': '0.119999997', 'game_z': '2983.780029297', 'angle_rad': '-2.804395033', 'sx': '1.154444415', 'sy': '1.122685432', 'sz': '0.889655191', 'threshold_x': '320.216996460', 'threshold_z': '2979.481509094', 'outward_x': '0.330843830', 'outward_z': '-0.943685520', 'shell_width': '19.209955069', 'shell_depth': '9.110069158', 'ground_storey_height': '4.031563388', 'upper_storey_height': '3.491551695', 'storeys': '3', 'door_width': '2.609044378', 'door_height': '3.078403456', 'door_local_x': '0.000000000', 'door_local_z': '4.555034579', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=309
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
