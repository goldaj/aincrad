"""E08440 — Maison-atelier de montage des pots à étiquette de planchette ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E08440', 'entrance_id': '108440', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+19_+11', 'plan_x': '2177.060000000', 'plan_z': '3121.620000000', 'game_x': '5011.060058594', 'game_y': '0.219999999', 'game_z': '2903.620117188', 'angle_rad': '2.712939777', 'sx': '1.079999976', 'sy': '0.937496066', 'sz': '0.837931028', 'threshold_x': '5009.276851654', 'threshold_z': '2899.718060303', 'outward_x': '-0.415645935', 'outward_z': '-0.909526501', 'shell_width': '17.971199593', 'shell_depth': '8.580413725', 'ground_storey_height': '3.366548373', 'upper_storey_height': '2.915612766', 'storeys': '3', 'door_width': '2.440799945', 'door_height': '2.570614213', 'door_local_x': '0.000000000', 'door_local_z': '4.290206862', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=188
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
