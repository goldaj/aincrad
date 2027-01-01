"""E08210 — Maison-atelier de préparation des petits pains ronds à trois entailles ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E08210', 'entrance_id': '108210', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+11', 'plan_x': '-593.110000000', 'plan_z': '3081.390000000', 'game_x': '2240.889892578', 'game_y': '0.269999981', 'game_z': '2863.389892578', 'angle_rad': '0.324107636', 'sx': '0.829444436', 'sy': '1.061337352', 'sz': '1.066379274', 'threshold_x': '2239.151128387', 'threshold_z': '2868.565488281', 'outward_x': '-0.318463009', 'outward_z': '0.947935289', 'shell_width': '13.801955418', 'shell_depth': '10.919723768', 'ground_storey_height': '4.063860720', 'upper_storey_height': '3.300759164', 'storeys': '2', 'door_width': '1.874544426', 'door_height': '2.910187019', 'door_local_x': '0.000000000', 'door_local_z': '5.459861884', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=260
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
