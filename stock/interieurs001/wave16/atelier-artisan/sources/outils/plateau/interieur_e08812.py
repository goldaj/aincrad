"""E08812 — Atelier des cordonniers de petites semelles de repos ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E08812', 'entrance_id': '108812', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+11', 'plan_x': '1314.590000000', 'plan_z': '3179.620000000', 'game_x': '4148.589843750', 'game_y': '0.149999991', 'game_z': '2961.620117188', 'angle_rad': '-0.127234498', 'sx': '0.734444443', 'sy': '1.004960537', 'sz': '0.838793129', 'threshold_x': '4149.134794579', 'threshold_z': '2965.880022888', 'outward_x': '0.126891484', 'outward_z': '0.991916605', 'shell_width': '12.221155524', 'shell_depth': '8.589241639', 'ground_storey_height': '3.847993896', 'upper_storey_height': '3.125427270', 'storeys': '2', 'door_width': '1.659844440', 'door_height': '2.755601792', 'door_local_x': '0.000000000', 'door_local_z': '4.294620820', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=313
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
