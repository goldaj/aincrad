"""E06021 — Atelier des réparateurs de petits tamis ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E06021', 'entrance_id': '106021', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+09', 'plan_x': '-1385.570000000', 'plan_z': '2698.240000000', 'game_x': '1448.430053711', 'game_y': '0.740000010', 'game_z': '2480.239990234', 'angle_rad': '0.312763005', 'sx': '1.052777804', 'sy': '0.985588610', 'sz': '1.256034472', 'threshold_x': '1446.451339111', 'threshold_z': '2486.358905029', 'outward_x': '-0.307688771', 'outward_z': '0.951487057', 'shell_width': '17.518222656', 'shell_depth': '12.861792991', 'ground_storey_height': '3.972907688', 'upper_storey_height': '3.065180578', 'storeys': '2', 'door_width': '2.379277837', 'door_height': '2.702483969', 'door_local_x': '0.000000000', 'door_local_z': '6.430896495', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=51
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
