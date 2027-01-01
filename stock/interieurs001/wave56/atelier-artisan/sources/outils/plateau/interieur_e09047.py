"""E09047 — Maison-atelier de broches à trois pétales et cœur rond ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E09047', 'entrance_id': '109047', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+11', 'plan_x': '-1481.320000000', 'plan_z': '3214.500000000', 'game_x': '1352.680053711', 'game_y': '0.103999995', 'game_z': '2996.500000000', 'angle_rad': '2.812074481', 'sx': '1.052777769', 'sy': '1.094625354', 'sz': '1.252586149', 'threshold_x': '1350.604811249', 'threshold_z': '2990.431801758', 'outward_x': '-0.323587162', 'outward_z': '-0.946198367', 'shell_width': '17.518222083', 'shell_depth': '12.826482165', 'ground_storey_height': '4.191320480', 'upper_storey_height': '3.404284850', 'storeys': '2', 'door_width': '2.379277759', 'door_height': '3.001462720', 'door_local_x': '0.000000000', 'door_local_z': '6.413241083', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=290
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
