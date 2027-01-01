"""E06180 — Maison-atelier de pots à col évasé et deux filets ondulés ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E06180', 'entrance_id': '106180', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+09', 'plan_x': '-849.030000000', 'plan_z': '2725.280000000', 'game_x': '1984.969970703', 'game_y': '0.710879982', 'game_z': '2507.280029297', 'angle_rad': '-2.737898014', 'sx': '1.416111148', 'sy': '1.066461325', 'sz': '1.019827575', 'threshold_x': '1987.021080170', 'threshold_z': '2502.478238831', 'outward_x': '0.392818665', 'outward_z': '-0.919615950', 'shell_width': '23.564089506', 'shell_depth': '10.443034372', 'ground_storey_height': '3.829662617', 'upper_storey_height': '3.316694720', 'storeys': '3', 'door_width': '3.200411195', 'door_height': '2.924236952', 'door_local_x': '0.000000000', 'door_local_z': '5.221517186', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=135
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
