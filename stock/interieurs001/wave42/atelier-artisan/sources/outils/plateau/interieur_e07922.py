"""E07922 — Maison-atelier de préparation des pains en trois tronçons ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E07922', 'entrance_id': '107922', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+10', 'plan_x': '2427.060000000', 'plan_z': '3027.930000000', 'game_x': '5261.060058594', 'game_y': '0.330279976', 'game_z': '2809.929931641', 'angle_rad': '-2.583261829', 'sx': '1.280555600', 'sy': '1.075380802', 'sz': '0.879310363', 'threshold_x': '5263.445125275', 'threshold_z': '2806.111544189', 'outward_x': '0.529771241', 'outward_z': '-0.848140573', 'shell_width': '21.308445187', 'shell_depth': '9.004138115', 'ground_storey_height': '4.018698058', 'upper_storey_height': '3.344434295', 'storeys': '3', 'door_width': '2.894055656', 'door_height': '2.948694160', 'door_local_x': '0.000000000', 'door_local_z': '4.502069058', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=263
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
