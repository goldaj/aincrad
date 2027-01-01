"""E09708 — Maison-atelier de plateaux à bol et petit fruit rond ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E09708', 'entrance_id': '109708', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+21_+12', 'plan_x': '2607.350000000', 'plan_z': '3307.800000000', 'game_x': '5441.350097656', 'game_y': '-0.010000000', 'game_z': '3089.800048828', 'angle_rad': '-2.554987512', 'sx': '1.136666648', 'sy': '1.066708684', 'sz': '0.967241379', 'threshold_x': '5444.091365051', 'threshold_z': '3085.675671387', 'outward_x': '0.553536896', 'outward_z': '-0.832824654', 'shell_width': '18.914133024', 'shell_depth': '9.904551723', 'ground_storey_height': '4.084427551', 'upper_storey_height': '3.317464007', 'storeys': '2', 'door_width': '2.568866625', 'door_height': '2.924915211', 'door_local_x': '0.000000000', 'door_local_z': '4.952275862', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=316
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
