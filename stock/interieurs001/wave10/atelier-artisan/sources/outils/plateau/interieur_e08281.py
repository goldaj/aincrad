"""E08281 — Atelier des protège-mains de cuisine ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E08281', 'entrance_id': '108281', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+11', 'plan_x': '870.110000000', 'plan_z': '3093.450000000', 'game_x': '3704.110107422', 'game_y': '0.258199990', 'game_z': '2875.449951172', 'angle_rad': '-0.126536361', 'sx': '0.730555584', 'sy': '1.023245692', 'sz': '1.183620726', 'threshold_x': '3704.874890594', 'threshold_z': '2881.461638184', 'outward_x': '0.126198959', 'outward_z': '0.992004951', 'shell_width': '12.156444914', 'shell_depth': '12.120276239', 'ground_storey_height': '3.918007756', 'upper_storey_height': '3.182294103', 'storeys': '2', 'door_width': '1.651055619', 'door_height': '2.805739688', 'door_local_x': '0.000000000', 'door_local_z': '6.060138120', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=267
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
