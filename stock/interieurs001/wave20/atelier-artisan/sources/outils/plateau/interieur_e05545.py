"""E05545 — Atelier des petits bols à trois bagues ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E05545', 'entrance_id': '105545', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+17_+09', 'plan_x': '1688.620000000', 'plan_z': '2619.880000000', 'game_x': '4522.620117188', 'game_y': '0.839999974', 'game_z': '2401.879882812', 'angle_rad': '-2.925171815', 'sx': '1.374999977', 'sy': '0.989678562', 'sz': '1.162068954', 'threshold_x': '4523.897747955', 'threshold_z': '2396.068884888', 'outward_x': '0.214735338', 'outward_z': '-0.976672276', 'shell_width': '22.879999610', 'shell_depth': '11.899586087', 'ground_storey_height': '3.789479213', 'upper_storey_height': '3.077900327', 'storeys': '2', 'door_width': '3.107499947', 'door_height': '2.713698616', 'door_local_x': '0.000000000', 'door_local_z': '5.949793044', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=49
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
