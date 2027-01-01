"""E07089 — Maison-atelier de pose de deux anses sur les petits pots ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E07089', 'entrance_id': '107089', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+10', 'plan_x': '2394.780000000', 'plan_z': '2878.350000000', 'game_x': '5228.779785156', 'game_y': '0.519999981', 'game_z': '2660.350097656', 'angle_rad': '-2.970550396', 'sx': '1.021666714', 'sy': '1.010930777', 'sz': '0.845689676', 'threshold_x': '5229.516780548', 'threshold_z': '2656.083349304', 'outward_x': '0.170209490', 'outward_z': '-0.985407900', 'shell_width': '17.000534126', 'shell_depth': '8.659862287', 'ground_storey_height': '3.777848312', 'upper_storey_height': '3.143994715', 'storeys': '3', 'door_width': '2.308966774', 'door_height': '2.771972189', 'door_local_x': '0.000000000', 'door_local_z': '4.329931143', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=96
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
