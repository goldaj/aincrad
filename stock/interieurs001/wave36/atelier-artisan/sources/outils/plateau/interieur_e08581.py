"""E08581 — Maison-atelier de préparation des galettes à cercle de noix ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E08581', 'entrance_id': '108581', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+21_+11', 'plan_x': '2563.280000000', 'plan_z': '3143.790000000', 'game_x': '5397.279785156', 'game_y': '0.196839988', 'game_z': '2925.790039062', 'angle_rad': '-2.567030290', 'sx': '0.920555551', 'sy': '0.971067667', 'sz': '0.898275852', 'threshold_x': '5399.779285889', 'threshold_z': '2921.929354858', 'outward_x': '0.543467478', 'outward_z': '-0.839430224', 'shell_width': '15.318044366', 'shell_depth': '9.198344728', 'ground_storey_height': '3.628879872', 'upper_storey_height': '3.020020444', 'storeys': '3', 'door_width': '2.080455545', 'door_height': '2.662667543', 'door_local_x': '0.000000000', 'door_local_z': '4.599172364', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=254
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
