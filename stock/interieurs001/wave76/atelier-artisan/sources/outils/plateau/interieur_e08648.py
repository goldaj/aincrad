"""E08648 — Maison-atelier de pains carrés à deux tresses diagonales ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E08648', 'entrance_id': '108648', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+11', 'plan_x': '1952.790000000', 'plan_z': '3153.770000000', 'game_x': '4786.790039062', 'game_y': '0.179999992', 'game_z': '2935.770019531', 'angle_rad': '0.417831819', 'sx': '0.718888886', 'sy': '1.075326085', 'sz': '0.942241390', 'threshold_x': '4784.832445526', 'threshold_z': '2940.179267273', 'outward_x': '-0.405779754', 'outward_z': '0.913970892', 'shell_width': '11.962311070', 'shell_depth': '9.648551829', 'ground_storey_height': '3.861495972', 'upper_storey_height': '3.344264125', 'storeys': '3', 'door_width': '1.624688883', 'door_height': '2.948544125', 'door_local_x': '0.000000000', 'door_local_z': '4.824275915', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=213
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
