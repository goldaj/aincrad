"""E07038 — Maison-atelier de décoration de petites coupelles à double incrustation ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E07038', 'entrance_id': '107038', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+10', 'plan_x': '-2201.850000000', 'plan_z': '2868.440000000', 'game_x': '632.150024414', 'game_y': '0.529999971', 'game_z': '2650.439941406', 'angle_rad': '3.104940739', 'sx': '0.717777770', 'sy': '1.142019987', 'sz': '0.840517263', 'threshold_x': '631.992330112', 'threshold_z': '2646.139383240', 'outward_x': '-0.036643709', 'outward_z': '-0.999328394', 'shell_width': '11.943822098', 'shell_depth': '8.606896778', 'ground_storey_height': '4.100993774', 'upper_storey_height': '3.551682160', 'storeys': '3', 'door_width': '1.622177761', 'door_height': '3.131418805', 'door_local_x': '0.000000000', 'door_local_z': '4.303448389', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=142
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
