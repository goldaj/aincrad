"""E09570 — Maison-atelier de sculpture de petites tortues à carapace de bois ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E09570', 'entrance_id': '109570', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+11', 'plan_x': '-720.530000000', 'plan_z': '3287.670000000', 'game_x': '2113.469970703', 'game_y': '0.010000000', 'game_z': '3069.669921875', 'angle_rad': '-2.792526797', 'sx': '0.853888881', 'sy': '1.047050118', 'sz': '0.837931048', 'threshold_x': '2114.937307892', 'threshold_z': '3065.638446045', 'outward_x': '0.342020149', 'outward_z': '-0.939692619', 'shell_width': '14.208710983', 'shell_depth': '8.580413928', 'ground_storey_height': '3.759956975', 'upper_storey_height': '3.256325868', 'storeys': '3', 'door_width': '1.929788872', 'door_height': '2.871011425', 'door_local_x': '0.000000000', 'door_local_z': '4.290206964', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=328
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
