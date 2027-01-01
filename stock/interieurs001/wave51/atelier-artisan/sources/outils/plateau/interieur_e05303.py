"""E05303 — Maison-atelier de miniatures de tabourets à pied évasé ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E05303', 'entrance_id': '105303', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+17_+09', 'plan_x': '1737.450000000', 'plan_z': '2581.690000000', 'game_x': '4571.450195312', 'game_y': '0.889999986', 'game_z': '2363.689941406', 'angle_rad': '0.223402146', 'sx': '1.325555612', 'sy': '1.077835321', 'sz': '0.882758609', 'threshold_x': '4570.448857193', 'threshold_z': '2368.097347412', 'outward_x': '-0.221548499', 'outward_z': '0.975149354', 'shell_width': '22.057245380', 'shell_depth': '9.039448154', 'ground_storey_height': '4.127031446', 'upper_storey_height': '3.352067850', 'storeys': '2', 'door_width': '2.995755683', 'door_height': '2.955424451', 'door_local_x': '0.000000000', 'door_local_z': '4.519724077', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=87
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
