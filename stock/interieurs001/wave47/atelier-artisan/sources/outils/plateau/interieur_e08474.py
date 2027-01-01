"""E08474 — Maison-atelier de présentation des petits plats à tranche de pain et deux baies ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E08474', 'entrance_id': '108474', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+11', 'plan_x': '-1287.870000000', 'plan_z': '3126.790000000', 'game_x': '1546.130004883', 'game_y': '0.209999993', 'game_z': '2908.790039062', 'angle_rad': '-0.045727628', 'sx': '1.283888841', 'sy': '0.952081978', 'sz': '0.981896529', 'threshold_x': '1546.359811745', 'threshold_z': '2913.812094116', 'outward_x': '0.045711694', 'outward_z': '0.998954674', 'shell_width': '21.363910311', 'shell_depth': '10.054620462', 'ground_storey_height': '3.645521895', 'upper_storey_height': '2.960974953', 'storeys': '2', 'door_width': '2.901588780', 'door_height': '2.610608785', 'door_local_x': '0.000000000', 'door_local_z': '5.027310231', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=255
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
