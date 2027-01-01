"""E09110 — Maison-atelier de maquettes de moulins à cage ajourée ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E09110', 'entrance_id': '109110', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+11', 'plan_x': '-1444.730000000', 'plan_z': '3223.820000000', 'game_x': '1389.270019531', 'game_y': '0.096719995', 'game_z': '3005.820068359', 'angle_rad': '-0.298625815', 'sx': '1.079444486', 'sy': '0.952428877', 'sz': '0.994827613', 'threshold_x': '1390.768568726', 'threshold_z': '3010.688155212', 'outward_x': '0.294207119', 'outward_z': '0.955741686', 'shell_width': '17.961956251', 'shell_depth': '10.187034759', 'ground_storey_height': '3.420172099', 'upper_storey_height': '2.962053809', 'storeys': '3', 'door_width': '2.439544539', 'door_height': '2.611559982', 'door_local_x': '0.000000000', 'door_local_z': '5.093517380', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=364
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
