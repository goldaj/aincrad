"""E07101 — Maison-atelier de fuseaux à fil et nœud de fin ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E07101', 'entrance_id': '107101', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+10', 'plan_x': '-2017.420000000', 'plan_z': '2880.720000000', 'game_x': '816.580017090', 'game_y': '0.519999981', 'game_z': '2662.719970703', 'angle_rad': '2.941403399', 'sx': '1.043333390', 'sy': '0.941663861', 'sz': '0.931896557', 'threshold_x': '815.631219025', 'threshold_z': '2658.043948364', 'outward_x': '-0.198854809', 'outward_z': '-0.980028961', 'shell_width': '17.361067615', 'shell_depth': '9.542620747', 'ground_storey_height': '3.381514926', 'upper_storey_height': '2.928574609', 'storeys': '3', 'door_width': '2.357933462', 'door_height': '2.582042308', 'door_local_x': '0.000000000', 'door_local_z': '4.771310374', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=141
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
