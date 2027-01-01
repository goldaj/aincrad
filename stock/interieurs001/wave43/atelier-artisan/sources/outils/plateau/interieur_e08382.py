"""E08382 — Maison-atelier de présentation des petits plats à deux bols et fruits ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E08382', 'entrance_id': '108382', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+14_+11', 'plan_x': '762.110000000', 'plan_z': '3111.690000000', 'game_x': '3596.110107422', 'game_y': '0.235239998', 'game_z': '2893.689941406', 'angle_rad': '-0.111177473', 'sx': '0.860555553', 'sy': '1.027222037', 'sz': '1.020689672', 'threshold_x': '3596.689917068', 'threshold_z': '2898.883608398', 'outward_x': '0.110948581', 'outward_z': '0.993826148', 'shell_width': '14.319644395', 'shell_depth': '10.451862236', 'ground_storey_height': '3.933233181', 'upper_storey_height': '3.194660536', 'storeys': '2', 'door_width': '1.944855549', 'door_height': '2.816642826', 'door_local_x': '0.000000000', 'door_local_z': '5.225931118', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=260
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
