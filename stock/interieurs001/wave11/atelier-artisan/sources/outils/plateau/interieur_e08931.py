"""E08931 — Atelier des sangles de malles ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E08931', 'entrance_id': '108931', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+11', 'plan_x': '-1494.260000000', 'plan_z': '3197.890000000', 'game_x': '1339.739990234', 'game_y': '0.120439999', 'game_z': '2979.889892578', 'angle_rad': '-0.244346107', 'sx': '1.297222213', 'sy': '0.955359697', 'sz': '0.972413797', 'threshold_x': '1340.944460983', 'threshold_z': '2984.720760803', 'outward_x': '0.241921907', 'outward_z': '0.970295723', 'shell_width': '21.585777616', 'shell_depth': '9.957517280', 'ground_storey_height': '3.570179189', 'upper_storey_height': '2.971168659', 'storeys': '3', 'door_width': '2.931722200', 'door_height': '2.619596290', 'door_local_x': '0.000000000', 'door_local_z': '4.978758640', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=249
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
