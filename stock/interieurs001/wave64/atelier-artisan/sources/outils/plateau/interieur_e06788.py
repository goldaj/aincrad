"""E06788 — Maison-atelier de cadres à tissage à deux bandes en biais inversé ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E06788', 'entrance_id': '106788', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+10', 'plan_x': '2036.200000000', 'plan_z': '2825.250000000', 'game_x': '4870.200195312', 'game_y': '0.589999974', 'game_z': '2607.250000000', 'angle_rad': '0.246265968', 'sx': '0.889999975', 'sy': '0.970086753', 'sz': '0.873275841', 'threshold_x': '4869.110193787', 'threshold_z': '2611.586274719', 'outward_x': '-0.243784293', 'outward_z': '0.969829479', 'shell_width': '14.809599589', 'shell_depth': '8.942344607', 'ground_storey_height': '3.483581531', 'upper_storey_height': '3.016969803', 'storeys': '3', 'door_width': '2.011399944', 'door_height': '2.659977878', 'door_local_x': '0.000000000', 'door_local_z': '4.471172303', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=205
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
