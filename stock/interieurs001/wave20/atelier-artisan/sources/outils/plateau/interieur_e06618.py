"""E06618 — Atelier des rubans textiles à tresse de trois fils ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E06618', 'entrance_id': '106618', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+10', 'plan_x': '-787.300000000', 'plan_z': '2796.790000000', 'game_x': '2046.699951172', 'game_y': '0.620000005', 'game_z': '2578.790039062', 'angle_rad': '-2.751511550', 'sx': '1.291111086', 'sy': '1.053396344', 'sz': '0.829310364', 'threshold_x': '2048.314575806', 'threshold_z': '2574.862942200', 'outward_x': '0.380263427', 'outward_z': '-0.924878222', 'shell_width': '21.484088478', 'shell_depth': '8.492138124', 'ground_storey_height': '3.936542138', 'upper_storey_height': '3.276062630', 'storeys': '3', 'door_width': '2.917911055', 'door_height': '2.888412776', 'door_local_x': '0.000000000', 'door_local_z': '4.246069062', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=132
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
