"""E09303 — Maison-atelier de montage des petites broches à cercle de perles ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E09303', 'entrance_id': '109303', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+11', 'plan_x': '-2170.220000000', 'plan_z': '3251.690000000', 'game_x': '663.780029297', 'game_y': '0.059999999', 'game_z': '3033.689941406', 'angle_rad': '-2.782752977', 'sx': '1.391666697', 'sy': '1.115610003', 'sz': '0.968103430', 'threshold_x': '665.520759583', 'threshold_z': '3029.048968506', 'outward_x': '0.351188054', 'outward_z': '-0.936304945', 'shell_width': '23.157333844', 'shell_depth': '9.913379119', 'ground_storey_height': '4.006155522', 'upper_storey_height': '3.469547111', 'storeys': '3', 'door_width': '3.145166736', 'door_height': '3.059002630', 'door_local_x': '0.000000000', 'door_local_z': '4.956689560', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=363
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
