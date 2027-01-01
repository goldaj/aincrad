"""E07906 — Maison-atelier de pots à trois feuilles en éventail ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E07906', 'entrance_id': '107906', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+10', 'plan_x': '746.270000000', 'plan_z': '3024.660000000', 'game_x': '3580.270019531', 'game_y': '0.340000004', 'game_z': '2806.659912109', 'angle_rad': '3.028844387', 'sx': '0.991111137', 'sy': '1.118528485', 'sz': '0.850862066', 'threshold_x': '3579.779881401', 'threshold_z': '2802.331158752', 'outward_x': '-0.112509539', 'outward_z': '-0.993650645', 'shell_width': '16.492089319', 'shell_depth': '8.712827558', 'ground_storey_height': '4.179940950', 'upper_storey_height': '3.478623589', 'storeys': '3', 'door_width': '2.239911169', 'door_height': '3.067005107', 'door_local_x': '0.000000000', 'door_local_z': '4.356413779', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=225
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
