"""E08512 — Maison-atelier de montage des sacoches à rabat étoilé ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E08512', 'entrance_id': '108512', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+14_+11', 'plan_x': '764.300000000', 'plan_z': '3133.500000000', 'game_x': '3598.300048828', 'game_y': '0.207999989', 'game_z': '2915.500000000', 'angle_rad': '2.947512040', 'sx': '1.004444446', 'sy': '1.009901762', 'sz': '0.859482742', 'threshold_x': '3597.451338654', 'threshold_z': '2911.182066956', 'outward_x': '-0.192864491', 'outward_z': '-0.981225401', 'shell_width': '16.713955585', 'shell_depth': '8.801103280', 'ground_storey_height': '3.866913847', 'upper_storey_height': '3.140794480', 'storeys': '2', 'door_width': '2.270044448', 'door_height': '2.769150631', 'door_local_x': '0.000000000', 'door_local_z': '4.400551640', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=315
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
