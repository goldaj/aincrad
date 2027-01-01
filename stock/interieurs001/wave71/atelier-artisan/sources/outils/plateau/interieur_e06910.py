"""E06910 — Maison-atelier de bobines à double bague et deux boutons latéraux ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E06910', 'entrance_id': '106910', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+10', 'plan_x': '1106.470000000', 'plan_z': '2846.730000000', 'game_x': '3940.469970703', 'game_y': '0.560000002', 'game_z': '2628.729980469', 'angle_rad': '3.004758838', 'sx': '1.209999987', 'sy': '1.025164366', 'sz': '1.224999990', 'threshold_x': '3939.614424667', 'threshold_z': '2622.516605835', 'outward_x': '-0.136407214', 'outward_z': '-0.990652851', 'shell_width': '20.134399788', 'shell_depth': '12.543999898', 'ground_storey_height': '3.831039235', 'upper_storey_height': '3.188261178', 'storeys': '3', 'door_width': '2.734599971', 'door_height': '2.811000691', 'door_local_x': '0.000000000', 'door_local_z': '6.271999949', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=144
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
