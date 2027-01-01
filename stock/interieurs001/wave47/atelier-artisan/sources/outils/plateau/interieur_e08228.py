"""E08228 — Maison-atelier de préparation des petits pains à trois bosses asymétriques ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E08228', 'entrance_id': '108228', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+11', 'plan_x': '2324.450000000', 'plan_z': '3083.840000000', 'game_x': '5158.450195312', 'game_y': '0.266639978', 'game_z': '2865.840087891', 'angle_rad': '-2.522175319', 'sx': '1.226666654', 'sy': '1.071106672', 'sz': '1.008620675', 'threshold_x': '5161.448291626', 'threshold_z': '2861.635359802', 'outward_x': '0.580560843', 'outward_z': '-0.814216868', 'shell_width': '20.411733125', 'shell_depth': '10.328275713', 'ground_storey_height': '4.101267448', 'upper_storey_height': '3.331141751', 'storeys': '2', 'door_width': '2.772266638', 'door_height': '2.936974495', 'door_local_x': '0.000000000', 'door_local_z': '5.164137857', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=278
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
