"""E08457 — Atelier des figurines de renards en bois ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E08457', 'entrance_id': '108457', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+01_+11', 'plan_x': '-2555.220000000', 'plan_z': '3124.180000000', 'game_x': '278.779998779', 'game_y': '0.215279996', 'game_z': '2906.179931641', 'angle_rad': '-0.657989173', 'sx': '0.880555550', 'sy': '0.992420197', 'sz': '1.249137952', 'threshold_x': '282.691072693', 'threshold_z': '2911.240270081', 'outward_x': '0.611527075', 'outward_z': '0.791223506', 'shell_width': '14.652444347', 'shell_depth': '12.791172626', 'ground_storey_height': '3.799976933', 'upper_storey_height': '3.086426811', 'storeys': '2', 'door_width': '1.990055542', 'door_height': '2.721216179', 'door_local_x': '0.000000000', 'door_local_z': '6.395586313', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=282
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
