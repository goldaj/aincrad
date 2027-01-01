"""E08423 — Maison-atelier de présentation des petits plateaux de pain et noix ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E08423', 'entrance_id': '108423', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+21_+11', 'plan_x': '2560.890000000', 'plan_z': '3118.020000000', 'game_x': '5394.890136719', 'game_y': '0.219999999', 'game_z': '2900.020019531', 'angle_rad': '-2.506641878', 'sx': '0.720555538', 'sy': '1.027431607', 'sz': '0.964655197', 'threshold_x': '5397.819665222', 'threshold_z': '2896.043598328', 'outward_x': '0.593137884', 'outward_z': '-0.805100894', 'shell_width': '11.990044148', 'shell_depth': '9.878069212', 'ground_storey_height': '3.689506902', 'upper_storey_height': '3.195312299', 'storeys': '3', 'door_width': '1.628455515', 'door_height': '2.817217467', 'door_local_x': '0.000000000', 'door_local_z': '4.939034606', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=301
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
