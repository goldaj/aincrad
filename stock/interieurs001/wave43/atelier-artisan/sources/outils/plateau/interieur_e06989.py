"""E06989 — Maison-atelier de montage des petits supports de notes sur pince ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E06989', 'entrance_id': '106989', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+10', 'plan_x': '-2016.250000000', 'plan_z': '2860.310000000', 'game_x': '817.750000000', 'game_y': '0.550000012', 'game_z': '2642.310058594', 'angle_rad': '2.908765734', 'sx': '1.056111148', 'sy': '1.103779435', 'sz': '1.109482719', 'threshold_x': '816.439331512', 'threshold_z': '2636.782779541', 'outward_x': '-0.230729086', 'outward_z': '-0.973018031', 'shell_width': '17.573689497', 'shell_depth': '11.361103047', 'ground_storey_height': '4.124823749', 'upper_storey_height': '3.432754043', 'storeys': '3', 'door_width': '2.386811194', 'door_height': '3.026563211', 'door_local_x': '0.000000000', 'door_local_z': '5.680551523', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=159
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
