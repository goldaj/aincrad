"""E06088 — Atelier des petites cruchettes à bec large ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E06088', 'entrance_id': '106088', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+05_+09', 'plan_x': '-1466.060000000', 'plan_z': '2709.620000000', 'game_x': '1367.939941406', 'game_y': '0.729999959', 'game_z': '2491.620117188', 'angle_rad': '-2.819230337', 'sx': '0.747222212', 'sy': '0.991215646', 'sz': '1.267241361', 'threshold_x': '1369.995479584', 'threshold_z': '2485.466054688', 'outward_x': '0.316808075', 'outward_z': '-0.948489664', 'shell_width': '12.433777612', 'shell_depth': '12.976551538', 'ground_storey_height': '3.795364710', 'upper_storey_height': '3.082680660', 'storeys': '2', 'door_width': '1.688722200', 'door_height': '2.717913302', 'door_local_x': '0.000000000', 'door_local_z': '6.488275769', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=140
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
