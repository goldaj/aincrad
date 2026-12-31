"""E07446 — Atelier des bandes tissées ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E07446', 'entrance_id': '107446', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+10', 'plan_x': '-2492.230000000', 'plan_z': '2938.350000000', 'game_x': '341.769989014', 'game_y': '0.449999988', 'game_z': '2720.350097656', 'angle_rad': '-2.824815401', 'sx': '1.420000035', 'sy': '1.020698547', 'sz': '0.869827560', 'threshold_x': '343.157285461', 'threshold_z': '2716.118168640', 'outward_x': '0.311505787', 'outward_z': '-0.950244255', 'shell_width': '23.628800588', 'shell_depth': '8.907034216', 'ground_storey_height': '3.908254738', 'upper_storey_height': '3.174372482', 'storeys': '2', 'door_width': '3.209200080', 'door_height': '2.798755417', 'door_local_x': '0.000000000', 'door_local_z': '4.453517108', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=184
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
