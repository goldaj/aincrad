"""E06862 — Maison-atelier de fuseaux à bande fine et deux boutons ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E06862', 'entrance_id': '106862', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+10', 'plan_x': '2360.050000000', 'plan_z': '2838.010000000', 'game_x': '5194.049804688', 'game_y': '0.569999993', 'game_z': '2620.010009766', 'angle_rad': '0.203679927', 'sx': '0.747222236', 'sy': '0.963013649', 'sz': '1.235344817', 'threshold_x': '5192.770425186', 'threshold_z': '2626.204230957', 'outward_x': '-0.202274551', 'outward_z': '0.979328855', 'shell_width': '12.433778014', 'shell_depth': '12.649930921', 'ground_storey_height': '3.598782006', 'upper_storey_height': '2.994972448', 'storeys': '3', 'door_width': '1.688722254', 'door_height': '2.640583426', 'door_local_x': '0.000000000', 'door_local_z': '6.324965461', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=193
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
