"""E05564 — Maison-atelier de plaques à relief en trois lignes ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E05564', 'entrance_id': '105564', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+09_+09', 'plan_x': '-375.930000000', 'plan_z': '2623.260000000', 'game_x': '2458.070068359', 'game_y': '0.838959992', 'game_z': '2405.260009766', 'angle_rad': '-2.546086298', 'sx': '1.012777798', 'sy': '1.099257588', 'sz': '0.829310327', 'threshold_x': '2460.451807404', 'threshold_z': '2401.744839783', 'outward_x': '0.560928021', 'outward_z': '-0.827864576', 'shell_width': '16.852622560', 'shell_depth': '8.492137748', 'ground_storey_height': '3.947434000', 'upper_storey_height': '3.418691100', 'storeys': '3', 'door_width': '2.288877824', 'door_height': '3.014164307', 'door_local_x': '0.000000000', 'door_local_z': '4.246068874', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=79
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
