"""E07898 — Atelier des pages de carnet lignées ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E07898', 'entrance_id': '107898', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+10', 'plan_x': '991.840000000', 'plan_z': '3023.990000000', 'game_x': '3825.840087891', 'game_y': '0.340000004', 'game_z': '2805.989990234', 'angle_rad': '3.020990403', 'sx': '0.901111109', 'sy': '1.056883335', 'sz': '1.031896515', 'threshold_x': '3825.204452248', 'threshold_z': '2800.745056152', 'outward_x': '-0.120310105', 'outward_z': '-0.992736359', 'shell_width': '14.994488848', 'shell_depth': '10.566620310', 'ground_storey_height': '3.795268056', 'upper_storey_height': '3.286907172', 'storeys': '3', 'door_width': '2.036511106', 'door_height': '2.897974105', 'door_local_x': '0.000000000', 'door_local_z': '5.283310155', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=184
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
