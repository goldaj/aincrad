"""E06007 — Pots à semer compartimentés ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E06007', 'entrance_id': '106007', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+09', 'plan_x': '-605.970000000', 'plan_z': '2695.290000000', 'game_x': '2228.030029297', 'game_y': '0.750000000', 'game_z': '2477.290039062', 'angle_rad': '-2.488490456', 'sx': '1.090000025', 'sy': '1.023575068', 'sz': '1.196551743', 'threshold_x': '2231.752721863', 'threshold_z': '2472.424480286', 'outward_x': '0.607653099', 'outward_z': '-0.794202563', 'shell_width': '18.137600414', 'shell_depth': '12.252689852', 'ground_storey_height': '3.825100027', 'upper_storey_height': '3.183318460', 'storeys': '3', 'door_width': '2.463400056', 'door_height': '2.806642835', 'door_local_x': '0.000000000', 'door_local_z': '6.126344926', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=145
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
