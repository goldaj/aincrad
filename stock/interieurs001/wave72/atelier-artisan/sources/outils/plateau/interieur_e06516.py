"""E06516 — Maison-atelier de tasses à anse en losange et nervure ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E06516', 'entrance_id': '106516', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+10', 'plan_x': '1196.710000000', 'plan_z': '2780.360000000', 'game_x': '4030.709960938', 'game_y': '0.639999986', 'game_z': '2562.360107422', 'angle_rad': '-0.081506876', 'sx': '1.101111141', 'sy': '1.048151135', 'sz': '1.179310380', 'threshold_x': '4031.201560326', 'threshold_z': '2568.378131104', 'outward_x': '0.081416659', 'outward_z': '0.996680153', 'shell_width': '18.322489389', 'shell_depth': '12.076138289', 'ground_storey_height': '3.916940793', 'upper_storey_height': '3.259750031', 'storeys': '3', 'door_width': '2.488511179', 'door_height': '2.874030413', 'door_local_x': '0.000000000', 'door_local_z': '6.038069144', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=94
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
