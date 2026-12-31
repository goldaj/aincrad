"""E05451 — Atelier des petits cadres de miroir à socle ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E05451', 'entrance_id': '105451', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+19_+09', 'plan_x': '2189.320000000', 'plan_z': '2606.130000000', 'game_x': '5023.319824219', 'game_y': '0.859999955', 'game_z': '2388.129882812', 'angle_rad': '-2.915048927', 'sx': '1.273888941', 'sy': '1.016802430', 'sz': '0.977586219', 'threshold_x': '5024.444056091', 'threshold_z': '2383.252532654', 'outward_x': '0.224610911', 'outward_z': '-0.974448531', 'shell_width': '21.197511979', 'shell_depth': '10.010482880', 'ground_storey_height': '4.098730596', 'upper_storey_height': '3.162255558', 'storeys': '2', 'door_width': '2.878989007', 'door_height': '2.788072263', 'door_local_x': '0.000000000', 'door_local_z': '5.005241440', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=30
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
