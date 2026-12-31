"""E08221 — Atelier des paniers à terre de jardin ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E08221', 'entrance_id': '108221', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+11', 'plan_x': '610.740000000', 'plan_z': '3082.810000000', 'game_x': '3444.739990234', 'game_y': '0.269999981', 'game_z': '2864.810058594', 'angle_rad': '-0.202109132', 'sx': '1.067222229', 'sy': '0.988379002', 'sz': '0.953448279', 'threshold_x': '3445.719914017', 'threshold_z': '2869.592349548', 'outward_x': '0.200735977', 'outward_z': '0.979645379', 'shell_width': '17.758577896', 'shell_depth': '9.763310380', 'ground_storey_height': '3.693572329', 'upper_storey_height': '3.073858695', 'storeys': '3', 'door_width': '2.411922238', 'door_height': '2.710135222', 'door_local_x': '0.000000000', 'door_local_z': '4.881655190', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=249
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
