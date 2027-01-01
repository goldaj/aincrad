"""E06866 — Maison-atelier de préparation des plis à rabats obliques ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E06866', 'entrance_id': '106866', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+12_+10', 'plan_x': '421.970000000', 'plan_z': '2838.810000000', 'game_x': '3255.969970703', 'game_y': '0.569999993', 'game_z': '2620.810058594', 'angle_rad': '0.701098747', 'sx': '1.032777794', 'sy': '1.104590416', 'sz': '0.965517238', 'threshold_x': '3252.781161499', 'threshold_z': '2624.587514954', 'outward_x': '-0.645057666', 'outward_z': '0.764133893', 'shell_width': '17.185422500', 'shell_depth': '9.886896518', 'ground_storey_height': '4.127854384', 'upper_storey_height': '3.435276194', 'storeys': '3', 'door_width': '2.334077815', 'door_height': '3.028786921', 'door_local_x': '0.000000000', 'door_local_z': '4.943448259', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=219
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
