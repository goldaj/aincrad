"""E08410 — Atelier des réparateurs de petites sangles cousues ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E08410', 'entrance_id': '108410', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+20_+11', 'plan_x': '2369.540000000', 'plan_z': '3115.340000000', 'game_x': '5203.540039062', 'game_y': '0.229999989', 'game_z': '2897.340087891', 'angle_rad': '-2.554289333', 'sx': '1.318333291', 'sy': '1.075374246', 'sz': '1.056034481', 'threshold_x': '5206.536098938', 'threshold_z': '2892.839181824', 'outward_x': '0.554118222', 'outward_z': '-0.832437983', 'shell_width': '21.937065967', 'shell_depth': '10.813793081', 'ground_storey_height': '4.117607987', 'upper_storey_height': '3.344413904', 'storeys': '2', 'door_width': '2.979433238', 'door_height': '2.948676182', 'door_local_x': '0.000000000', 'door_local_z': '5.406896541', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=299
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
