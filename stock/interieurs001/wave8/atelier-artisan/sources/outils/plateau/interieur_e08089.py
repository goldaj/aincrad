"""E08089 — Atelier des jardinières de fenêtre ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E08089', 'entrance_id': '108089', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+11', 'plan_x': '765.190000000', 'plan_z': '3060.460000000', 'game_x': '3599.189941406', 'game_y': '0.299999982', 'game_z': '2842.459960938', 'angle_rad': '-0.128281698', 'sx': '1.154444477', 'sy': '0.959683120', 'sz': '1.144827641', 'threshold_x': '3599.939806213', 'threshold_z': '2848.273315430', 'outward_x': '0.127930150', 'outward_z': '0.991783180', 'shell_width': '19.209956103', 'shell_depth': '11.723035047', 'ground_storey_height': '3.868482658', 'upper_storey_height': '2.984614504', 'storeys': '2', 'door_width': '2.609044519', 'door_height': '2.631451116', 'door_local_x': '0.000000000', 'door_local_z': '5.861517524', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=214
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
