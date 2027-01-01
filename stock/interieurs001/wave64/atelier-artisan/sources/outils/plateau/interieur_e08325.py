"""E08325 — Maison-atelier de petits étuis à bride double et bouton ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E08325', 'entrance_id': '108325', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+11', 'plan_x': '-2484.730000000', 'plan_z': '3102.370000000', 'game_x': '349.269989014', 'game_y': '0.250000000', 'game_z': '2884.370117188', 'angle_rad': '0.285186790', 'sx': '0.817222227', 'sy': '1.113396049', 'sz': '1.140517210', 'threshold_x': '347.627137909', 'threshold_z': '2889.973704834', 'outward_x': '-0.281336701', 'outward_z': '0.959609119', 'shell_width': '13.598577851', 'shell_depth': '11.678896226', 'ground_storey_height': '4.160761033', 'upper_storey_height': '3.462661711', 'storeys': '3', 'door_width': '1.846922232', 'door_height': '3.052931965', 'door_local_x': '0.000000000', 'door_local_z': '5.839448113', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=311
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
