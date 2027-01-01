"""E08463 — Maison-atelier de présentation des petits plats à coupe et tranche ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E08463', 'entrance_id': '108463', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+11', 'plan_x': '-1886.800000000', 'plan_z': '3125.220000000', 'game_x': '947.200012207', 'game_y': '0.211119995', 'game_z': '2907.219970703', 'angle_rad': '0.587303306', 'sx': '1.193888914', 'sy': '1.075903296', 'sz': '0.892241371', 'threshold_x': '944.668647461', 'threshold_z': '2911.022777100', 'outward_x': '-0.554118210', 'outward_z': '0.832437991', 'shell_width': '19.866311527', 'shell_depth': '9.136551640', 'ground_storey_height': '4.020650619', 'upper_storey_height': '3.346059252', 'storeys': '3', 'door_width': '2.698188945', 'door_height': '2.950126839', 'door_local_x': '0.000000000', 'door_local_z': '4.568275820', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=244
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
