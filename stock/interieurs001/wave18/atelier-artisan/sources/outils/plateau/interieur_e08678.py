"""E08678 — Atelier des étuis de carnet à rabats croisés ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E08678', 'entrance_id': '108678', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+11', 'plan_x': '-1041.300000000', 'plan_z': '3159.640000000', 'game_x': '1792.699951172', 'game_y': '0.170000002', 'game_z': '2941.639892578', 'angle_rad': '0.494800836', 'sx': '0.857777759', 'sy': '1.060658574', 'sz': '1.193965570', 'threshold_x': '1789.797104797', 'threshold_z': '2947.019810791', 'outward_x': '-0.474856383', 'outward_z': '0.880063302', 'shell_width': '14.273421913', 'shell_depth': '12.226207433', 'ground_storey_height': '3.808824940', 'upper_storey_height': '3.298648165', 'storeys': '3', 'door_width': '1.938577736', 'door_height': '2.908325810', 'door_local_x': '0.000000000', 'door_local_z': '6.113103717', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=287
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
