"""E06000 — Maison-atelier de plaques à relief en rosace ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E06000', 'entrance_id': '106000', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+09', 'plan_x': '-767.840000000', 'plan_z': '2694.520000000', 'game_x': '2066.159912109', 'game_y': '0.750000000', 'game_z': '2476.520019531', 'angle_rad': '0.376292983', 'sx': '0.807777800', 'sy': '0.945972502', 'sz': '1.195689616', 'threshold_x': '2063.910253296', 'threshold_z': '2482.213618774', 'outward_x': '-0.367475353', 'outward_z': '0.930033260', 'shell_width': '13.441422597', 'shell_depth': '12.243861665', 'ground_storey_height': '3.535099241', 'upper_storey_height': '2.941974482', 'storeys': '3', 'door_width': '1.825577829', 'door_height': '2.593856601', 'door_local_x': '0.000000000', 'door_local_z': '6.121930833', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=127
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
