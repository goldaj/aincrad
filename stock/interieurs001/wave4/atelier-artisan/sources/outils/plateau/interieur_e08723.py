"""E08723 — Aiguilles et navettes de tissage ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E08723', 'entrance_id': '108723', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+16_+11', 'plan_x': '1267.310000000', 'plan_z': '3166.370000000', 'game_x': '4101.310058594', 'game_y': '0.159999996', 'game_z': '2948.370117188', 'angle_rad': '3.022212145', 'sx': '1.143888941', 'sy': '0.943225682', 'sz': '1.171551769', 'threshold_x': '4100.595672760', 'threshold_z': '2942.414464722', 'outward_x': '-0.119097148', 'outward_z': '-0.992882606', 'shell_width': '19.034311979', 'shell_depth': '11.996690112', 'ground_storey_height': '3.802142723', 'upper_storey_height': '2.933431870', 'storeys': '2', 'door_width': '2.585189007', 'door_height': '2.586324819', 'door_local_x': '0.000000000', 'door_local_z': '5.998345056', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=354
ROLE_INDEX=31
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
