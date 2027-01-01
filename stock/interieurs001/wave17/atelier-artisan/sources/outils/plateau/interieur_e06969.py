"""E06969 — Atelier des gardiens de réserves de linge plié ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E06969', 'entrance_id': '106969', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+10', 'plan_x': '1930.260000000', 'plan_z': '2856.660000000', 'game_x': '4764.259765625', 'game_y': '0.550000012', 'game_z': '2638.659912109', 'angle_rad': '0.288502930', 'sx': '1.418333316', 'sy': '0.985840738', 'sz': '1.219827595', 'threshold_x': '4762.482807617', 'threshold_z': '2644.647307739', 'outward_x': '-0.284517347', 'outward_z': '0.958670892', 'shell_width': '23.601066386', 'shell_depth': '12.491034575', 'ground_storey_height': '3.684086837', 'upper_storey_height': '3.065964695', 'storeys': '3', 'door_width': '3.205433295', 'door_height': '2.703175303', 'door_local_x': '0.000000000', 'door_local_z': '6.245517288', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=203
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
