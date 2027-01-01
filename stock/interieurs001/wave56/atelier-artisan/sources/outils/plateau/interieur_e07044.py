"""E07044 — Maison-atelier de chevalets de livres à trois appuis ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E07044', 'entrance_id': '107044', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+10', 'plan_x': '-2149.160000000', 'plan_z': '2869.050000000', 'game_x': '684.840026855', 'game_y': '0.529999971', 'game_z': '2651.050048828', 'angle_rad': '3.128153619', 'sx': '1.086111157', 'sy': '1.032755852', 'sz': '1.049137918', 'threshold_x': '684.767840090', 'threshold_z': '2645.678947754', 'outward_x': '-0.013438630', 'outward_z': '-0.999909698', 'shell_width': '18.072889656', 'shell_depth': '10.743172284', 'ground_storey_height': '3.708626264', 'upper_storey_height': '3.211870699', 'storeys': '3', 'door_width': '2.454611215', 'door_height': '2.831816545', 'door_local_x': '0.000000000', 'door_local_z': '5.371586142', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=214
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
