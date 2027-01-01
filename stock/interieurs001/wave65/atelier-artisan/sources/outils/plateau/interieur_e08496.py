"""E08496 — Maison-atelier de plateaux avec coupe et tranche de fromage ronde ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E08496', 'entrance_id': '108496', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+11', 'plan_x': '786.560000000', 'plan_z': '3130.220000000', 'game_x': '3620.560058594', 'game_y': '0.209999993', 'game_z': '2912.219970703', 'angle_rad': '-0.129677959', 'sx': '1.104444463', 'sy': '0.965091228', 'sz': '1.009482754', 'threshold_x': '3621.228428879', 'threshold_z': '2917.345125122', 'outward_x': '0.129314813', 'outward_z': '0.991603590', 'shell_width': '18.377955860', 'shell_depth': '10.337103396', 'ground_storey_height': '3.606545921', 'upper_storey_height': '3.001433721', 'storeys': '3', 'door_width': '2.496044486', 'door_height': '2.646280149', 'door_local_x': '0.000000000', 'door_local_z': '5.168551698', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=277
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
