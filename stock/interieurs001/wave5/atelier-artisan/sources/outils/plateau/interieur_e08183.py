"""E08183 — Porte-rouleaux pour linge ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E08183', 'entrance_id': '108183', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+11', 'plan_x': '861.120000000', 'plan_z': '3076.130000000', 'game_x': '3695.120117188', 'game_y': '0.277480006', 'game_z': '2858.129882812', 'angle_rad': '-0.166678942', 'sx': '1.261111121', 'sy': '0.965576828', 'sz': '1.087930990', 'threshold_x': '3696.044260406', 'threshold_z': '2863.622893066', 'outward_x': '0.165908238', 'outward_z': '0.986141195', 'shell_width': '20.984889053', 'shell_depth': '11.140413339', 'ground_storey_height': '3.467386388', 'upper_storey_height': '3.002943934', 'storeys': '3', 'door_width': '2.850111133', 'door_height': '2.647611661', 'door_local_x': '0.000000000', 'door_local_z': '5.570206669', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=233
ROLE_INDEX=35
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
