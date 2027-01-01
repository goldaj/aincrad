"""E06134 — Atelier des petits rubans à nœud double ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E06134', 'entrance_id': '106134', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+08_+09', 'plan_x': '-762.790000000', 'plan_z': '2716.300000000', 'game_x': '2071.209960938', 'game_y': '0.719999969', 'game_z': '2498.300048828', 'angle_rad': '0.466526519', 'sx': '0.926666647', 'sy': '1.033605099', 'sz': '1.236206952', 'threshold_x': '2068.363090210', 'threshold_z': '2503.953045654', 'outward_x': '-0.449786714', 'outward_z': '0.893135998', 'shell_width': '15.419733014', 'shell_depth': '12.658759190', 'ground_storey_height': '4.166462153', 'upper_storey_height': '3.214511857', 'storeys': '2', 'door_width': '2.094266623', 'door_height': '2.834145181', 'door_local_x': '0.000000000', 'door_local_z': '6.329379595', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=133
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
