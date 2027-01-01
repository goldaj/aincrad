"""E07795 — Maison-atelier de mise en pot des jeunes pousses ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E07795', 'entrance_id': '107795', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+10', 'plan_x': '-2154.510000000', 'plan_z': '3003.840000000', 'game_x': '679.489990234', 'game_y': '0.366640002', 'game_z': '2785.840087891', 'angle_rad': '0.030892326', 'sx': '0.753888894', 'sy': '1.039726019', 'sz': '0.950000028', 'threshold_x': '679.339753847', 'threshold_z': '2790.701767273', 'outward_x': '-0.030887413', 'outward_z': '0.999522870', 'shell_width': '12.544711196', 'shell_depth': '9.728000285', 'ground_storey_height': '3.981110926', 'upper_storey_height': '3.233547919', 'storeys': '2', 'door_width': '1.703788900', 'door_height': '2.850928744', 'door_local_x': '0.000000000', 'door_local_z': '4.864000143', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=200
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
