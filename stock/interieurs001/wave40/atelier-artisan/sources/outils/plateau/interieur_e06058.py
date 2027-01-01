"""E06058 — Maison-atelier de montage des porte-tasses à branches croisées ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E06058', 'entrance_id': '106058', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+17_+09', 'plan_x': '1660.890000000', 'plan_z': '2704.300000000', 'game_x': '4494.890136719', 'game_y': '0.734799981', 'game_z': '2486.300048828', 'angle_rad': '-2.934771150', 'sx': '1.351111125', 'sy': '1.050160170', 'sz': '1.092241361', 'threshold_x': '4496.038511658', 'threshold_z': '2480.826952515', 'outward_x': '0.205350185', 'outward_z': '-0.978688562', 'shell_width': '22.482489120', 'shell_depth': '11.184551535', 'ground_storey_height': '3.924448554', 'upper_storey_height': '3.265998127', 'storeys': '3', 'door_width': '3.053511143', 'door_height': '2.879539185', 'door_local_x': '0.000000000', 'door_local_z': '5.592275767', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=88
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
