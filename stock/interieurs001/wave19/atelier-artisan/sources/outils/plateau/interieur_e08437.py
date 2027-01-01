"""E08437 — Atelier des petits pains tressés courts ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E08437', 'entrance_id': '108437', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+04_+11', 'plan_x': '-1744.120000000', 'plan_z': '3121.000000000', 'game_x': '1089.880004883', 'game_y': '0.219999999', 'game_z': '2903.000000000', 'angle_rad': '0.655545662', 'sx': '1.016666663', 'sy': '0.948191881', 'sz': '0.885344839', 'threshold_x': '1087.116745911', 'threshold_z': '2906.593351746', 'outward_x': '-0.609591889', 'outward_z': '0.792715415', 'shell_width': '16.917333280', 'shell_depth': '9.065931152', 'ground_storey_height': '3.822161473', 'upper_storey_height': '2.948876750', 'storeys': '2', 'door_width': '2.297666659', 'door_height': '2.599942138', 'door_local_x': '0.000000000', 'door_local_z': '4.532965576', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=293
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
