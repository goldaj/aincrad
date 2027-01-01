"""E05981 — Maison-atelier de montage de lampes à poignée torsadée ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E05981', 'entrance_id': '105981', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+09', 'plan_x': '547.420000000', 'plan_z': '2692.160000000', 'game_x': '3381.419921875', 'game_y': '0.753359973', 'game_z': '2474.159912109', 'angle_rad': '0.650309686', 'sx': '0.923333362', 'sy': '1.013757348', 'sz': '0.957758632', 'threshold_x': '3378.451045837', 'threshold_z': '2478.062768250', 'outward_x': '-0.605432912', 'outward_z': '0.795896343', 'shell_width': '15.364267143', 'shell_depth': '9.807448389', 'ground_storey_height': '4.086455870', 'upper_storey_height': '3.152785352', 'storeys': '2', 'door_width': '2.086733398', 'door_height': '2.779722648', 'door_local_x': '0.000000000', 'door_local_z': '4.903724195', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=119
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
