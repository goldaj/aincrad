"""E07956 — Maison-atelier de petits treillis à barre diagonale et arc ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E07956', 'entrance_id': '107956', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+10', 'plan_x': '-1789.270000000', 'plan_z': '3033.520000000', 'game_x': '1044.729980469', 'game_y': '0.327919990', 'game_z': '2815.520019531', 'angle_rad': '-2.469466359', 'sx': '0.885555576', 'sy': '1.085844159', 'sz': '0.955172399', 'threshold_x': '1047.775045471', 'threshold_z': '2811.693219299', 'outward_x': '0.622651217', 'outward_z': '-0.782499496', 'shell_width': '14.735644777', 'shell_depth': '9.780965368', 'ground_storey_height': '4.057799623', 'upper_storey_height': '3.376975335', 'storeys': '3', 'door_width': '2.001355601', 'door_height': '2.977384684', 'door_local_x': '0.000000000', 'door_local_z': '4.890482684', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=189
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
