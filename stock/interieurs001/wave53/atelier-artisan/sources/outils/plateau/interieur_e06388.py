"""E06388 — Maison-atelier de saladiers à bord à vagues ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E06388', 'entrance_id': '106388', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+09', 'plan_x': '-2294.940000000', 'plan_z': '2759.340000000', 'game_x': '539.059997559', 'game_y': '0.669999957', 'game_z': '2541.340087891', 'angle_rad': '-2.816437798', 'sx': '0.792222225', 'sy': '0.975627065', 'sz': '1.176724184', 'threshold_x': '540.984662018', 'threshold_z': '2535.630953369', 'outward_x': '0.319455531', 'outward_z': '-0.947601268', 'shell_width': '13.182577829', 'shell_depth': '12.049655641', 'ground_storey_height': '3.735676031', 'upper_storey_height': '3.034200171', 'storeys': '2', 'door_width': '1.790422229', 'door_height': '2.675169411', 'door_local_x': '0.000000000', 'door_local_z': '6.024827820', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=171
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
