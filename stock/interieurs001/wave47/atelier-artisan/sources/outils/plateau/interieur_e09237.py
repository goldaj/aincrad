"""E09237 — Maison-atelier de montage des petites maquettes de table de jeu ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E09237', 'entrance_id': '109237', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+11', 'plan_x': '-1916.560000000', 'plan_z': '3241.720000000', 'game_x': '917.440002441', 'game_y': '0.070000000', 'game_z': '3023.719970703', 'angle_rad': '2.583785420', 'sx': '0.951666640', 'sy': '1.032159686', 'sz': '1.139655178', 'threshold_x': '914.351360779', 'threshold_z': '3018.769423218', 'outward_x': '-0.529327090', 'outward_z': '-0.848417840', 'shell_width': '15.835732890', 'shell_depth': '11.670069019', 'ground_storey_height': '3.706485433', 'upper_storey_height': '3.210016624', 'storeys': '3', 'door_width': '2.150766606', 'door_height': '2.830181859', 'door_local_x': '0.000000000', 'door_local_z': '5.835034509', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=297
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
