"""E06897 — Maison-atelier de montage des petits carnets à page pendante ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E06897', 'entrance_id': '106897', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+13_+10', 'plan_x': '534.270000000', 'plan_z': '2844.380000000', 'game_x': '3368.270019531', 'game_y': '0.564480007', 'game_z': '2626.379882812', 'angle_rad': '-2.406809044', 'sx': '1.018888860', 'sy': '0.968187690', 'sz': '0.837068930', 'threshold_x': '3371.143329163', 'threshold_z': '2623.199927979', 'outward_x': '0.670426615', 'outward_z': '-0.741975844', 'shell_width': '16.954310636', 'shell_depth': '8.571585847', 'ground_storey_height': '3.618117397', 'upper_storey_height': '3.011063715', 'storeys': '3', 'door_width': '2.302688824', 'door_height': '2.654770645', 'door_local_x': '0.000000000', 'door_local_z': '4.285792924', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=142
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
