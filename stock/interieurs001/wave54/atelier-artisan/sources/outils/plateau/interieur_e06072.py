"""E06072 — Maison-atelier de porte-bougies à trois coupelles ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E06072', 'entrance_id': '106072', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+09', 'plan_x': '1057.510000000', 'plan_z': '2706.660000000', 'game_x': '3891.510009766', 'game_y': '0.729999959', 'game_z': '2488.659912109', 'angle_rad': '2.977357173', 'sx': '1.400555597', 'sy': '1.060805321', 'sz': '0.881896565', 'threshold_x': '3890.771764908', 'threshold_z': '2484.205361328', 'outward_x': '-0.163498147', 'outward_z': '-0.986543641', 'shell_width': '23.305245130', 'shell_depth': '9.030620828', 'ground_storey_height': '4.061823573', 'upper_storey_height': '3.299104548', 'storeys': '2', 'door_width': '3.165255649', 'door_height': '2.908728189', 'door_local_x': '0.000000000', 'door_local_z': '4.515310414', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=113
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
