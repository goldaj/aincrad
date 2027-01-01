"""E07410 — Maison-atelier de pains ovales à deux feuilles près du bord ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E07410', 'entrance_id': '107410', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+10', 'plan_x': '-2263.650000000', 'plan_z': '2934.120000000', 'game_x': '570.349975586', 'game_y': '0.455519974', 'game_z': '2716.120117188', 'angle_rad': '-0.035604717', 'sx': '1.245000016', 'sy': '0.944567025', 'sz': '1.168103489', 'threshold_x': '570.562871361', 'threshold_z': '2722.097016602', 'outward_x': '0.035597195', 'outward_z': '0.999366219', 'shell_width': '20.716800263', 'shell_depth': '11.961379723', 'ground_storey_height': '3.529846971', 'upper_storey_height': '2.937603447', 'storeys': '3', 'door_width': '2.813700036', 'door_height': '2.590002782', 'door_local_x': '0.000000000', 'door_local_z': '5.980689861', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=236
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
