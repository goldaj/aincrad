"""E09440 — Maison-atelier de pochettes à insert courbe et pastille oblique ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E09440', 'entrance_id': '109440', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+11', 'plan_x': '-2106.890000000', 'plan_z': '3270.720000000', 'game_x': '727.109985352', 'game_y': '0.039120000', 'game_z': '3052.719970703', 'angle_rad': '-0.497593399', 'sx': '1.065555542', 'sy': '1.069392800', 'sz': '1.118103481', 'threshold_x': '729.842449341', 'threshold_z': '3057.750449219', 'outward_x': '0.477312162', 'outward_z': '0.878733805', 'shell_width': '17.730844224', 'shell_depth': '11.449379642', 'ground_storey_height': '3.996320895', 'upper_storey_height': '3.325811609', 'storeys': '3', 'door_width': '2.408155526', 'door_height': '2.932275059', 'door_local_x': '0.000000000', 'door_local_z': '5.724689821', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=273
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
