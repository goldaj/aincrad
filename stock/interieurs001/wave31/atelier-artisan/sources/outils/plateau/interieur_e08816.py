"""E08816 — Maison-atelier de sculpture de petits chevaux sans bascule ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E08816', 'entrance_id': '108816', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+11', 'plan_x': '-752.090000000', 'plan_z': '3180.250000000', 'game_x': '2081.909912109', 'game_y': '0.149999991', 'game_z': '2962.250000000', 'angle_rad': '0.407185317', 'sx': '1.220000016', 'sy': '1.083438754', 'sz': '0.922413772', 'threshold_x': '2080.039575195', 'threshold_z': '2966.586621704', 'outward_x': '-0.396026348', 'outward_z': '0.918239147', 'shell_width': '20.300800273', 'shell_depth': '9.445517027', 'ground_storey_height': '4.048810624', 'upper_storey_height': '3.369494525', 'storeys': '3', 'door_width': '2.757200037', 'door_height': '2.970789064', 'door_local_x': '0.000000000', 'door_local_z': '4.722758513', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=350
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
