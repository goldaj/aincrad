"""E07944 — Maison-atelier de fabrication des jardinières à casiers centraux ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E07944', 'entrance_id': '107944', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+10', 'plan_x': '-986.270000000', 'plan_z': '3032.160000000', 'game_x': '1847.729980469', 'game_y': '0.329999983', 'game_z': '2814.159912109', 'angle_rad': '-0.050265482', 'sx': '0.954999971', 'sy': '1.078275442', 'sz': '1.062931054', 'threshold_x': '1848.003420448', 'threshold_z': '2819.595245361', 'outward_x': '0.050244318', 'outward_z': '0.998736957', 'shell_width': '15.891199509', 'shell_depth': '10.884413991', 'ground_storey_height': '4.128716668', 'upper_storey_height': '3.353436625', 'storeys': '2', 'door_width': '2.158299933', 'door_height': '2.956631262', 'door_local_x': '0.000000000', 'door_local_z': '5.442206996', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=274
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
