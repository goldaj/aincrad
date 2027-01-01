"""E06767 — Maison-atelier de montage des petits pompons sur tige ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E06767', 'entrance_id': '106767', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+13_+10', 'plan_x': '705.560000000', 'plan_z': '2821.170000000', 'game_x': '3539.560058594', 'game_y': '0.597319961', 'game_z': '2603.169921875', 'angle_rad': '2.669830153', 'sx': '0.767222249', 'sy': '1.031516314', 'sz': '1.111206867', 'threshold_x': '3536.974480591', 'threshold_z': '2598.102001038', 'outward_x': '-0.454456971', 'outward_z': '-0.890768691', 'shell_width': '12.766578221', 'shell_depth': '11.378758320', 'ground_storey_height': '3.704175082', 'upper_storey_height': '3.208015735', 'storeys': '3', 'door_width': '1.733922282', 'door_height': '2.828417732', 'door_local_x': '0.000000000', 'door_local_z': '5.689379160', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=184
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
