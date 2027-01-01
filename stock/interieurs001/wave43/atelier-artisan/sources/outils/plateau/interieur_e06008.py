"""E06008 — Maison-atelier de glaçage de vases à lèvres évasées ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E06008', 'entrance_id': '106008', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+09', 'plan_x': '2232.840000000', 'plan_z': '2695.610000000', 'game_x': '5066.839843750', 'game_y': '0.749559999', 'game_z': '2477.610107422', 'angle_rad': '0.201760067', 'sx': '1.025555512', 'sy': '1.074042201', 'sz': '0.884482773', 'threshold_x': '5065.932349167', 'threshold_z': '2482.046799316', 'outward_x': '-0.200394005', 'outward_z': '0.979715389', 'shell_width': '17.065243714', 'shell_depth': '9.057103596', 'ground_storey_height': '3.856885544', 'upper_storey_height': '3.340271245', 'storeys': '3', 'door_width': '2.317755456', 'door_height': '2.945023715', 'door_local_x': '0.000000000', 'door_local_z': '4.528551798', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=157
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
