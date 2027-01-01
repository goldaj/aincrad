"""E05195 — Maison-atelier de fabrication des petits casiers à dossiers obliques ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E05195', 'entrance_id': '105195', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+09', 'plan_x': '-693.110000000', 'plan_z': '2564.700000000', 'game_x': '2140.889892578', 'game_y': '0.913199961', 'game_z': '2346.699951172', 'angle_rad': '-2.719397506', 'sx': '0.909444459', 'sy': '1.004681349', 'sz': '0.936206876', 'threshold_x': '2142.854046021', 'threshold_z': '2342.327470703', 'outward_x': '0.409763834', 'outward_z': '-0.912191647', 'shell_width': '15.133155792', 'shell_depth': '9.586758408', 'ground_storey_height': '4.049870517', 'upper_storey_height': '3.124558995', 'storeys': '2', 'door_width': '2.055344477', 'door_height': '2.754836258', 'door_local_x': '0.000000000', 'door_local_z': '4.793379204', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=65
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
