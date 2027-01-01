"""E05680 — Maison-atelier de pots à deux cols et trois filets courts ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E05680', 'entrance_id': '105680', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+12_+09', 'plan_x': '427.940000000', 'plan_z': '2643.030000000', 'game_x': '3261.939941406', 'game_y': '0.819880009', 'game_z': '2425.030029297', 'angle_rad': '0.671777234', 'sx': '1.335555554', 'sy': '1.049955130', 'sz': '1.264655166', 'threshold_x': '3257.910022278', 'threshold_z': '2430.098147583', 'outward_x': '-0.622378040', 'outward_z': '0.782716791', 'shell_width': '22.223644412', 'shell_depth': '12.950068902', 'ground_storey_height': '3.770388870', 'upper_storey_height': '3.265360453', 'storeys': '3', 'door_width': '3.018355551', 'door_height': '2.878976965', 'door_local_x': '0.000000000', 'door_local_z': '6.475034451', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=120
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
