"""E07829 — Maison-atelier de préparation des petits pains en épi ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E07829', 'entrance_id': '107829', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+10', 'plan_x': '1361.010000000', 'plan_z': '3010.590000000', 'game_x': '4195.009765625', 'game_y': '0.359999985', 'game_z': '2792.590087891', 'angle_rad': '2.853613350', 'sx': '1.206666713', 'sy': '1.071382999', 'sz': '0.923275848', 'threshold_x': '4193.667176056', 'threshold_z': '2788.057581787', 'outward_x': '-0.284015323', 'outward_z': '-0.958819741', 'shell_width': '20.078934100', 'shell_depth': '9.454344679', 'ground_storey_height': '4.102325505', 'upper_storey_height': '3.332001128', 'storeys': '2', 'door_width': '2.727066771', 'door_height': '2.937732184', 'door_local_x': '0.000000000', 'door_local_z': '4.727172340', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=267
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
