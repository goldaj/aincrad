"""E05736 — Maison-atelier de montage des petits supports de vaisselle à trois pattes ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E05736', 'entrance_id': '105736', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+09', 'plan_x': '1098.490000000', 'plan_z': '2651.580000000', 'game_x': '3932.489990234', 'game_y': '0.805679977', 'game_z': '2433.580078125', 'angle_rad': '-0.099483768', 'sx': '0.762777763', 'sy': '1.021744490', 'sz': '1.255172449', 'threshold_x': '3933.128266907', 'threshold_z': '2439.974785767', 'outward_x': '0.099319750', 'outward_z': '0.995055570', 'shell_width': '12.692621979', 'shell_depth': '12.852965873', 'ground_storey_height': '4.118652038', 'upper_storey_height': '3.177625363', 'storeys': '2', 'door_width': '1.723877745', 'door_height': '2.801623391', 'door_local_x': '0.000000000', 'door_local_z': '6.426482936', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=57
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
