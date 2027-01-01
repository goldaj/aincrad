"""E08716 — Maison-atelier de treillis à nervures en deux bandes verticales ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E08716', 'entrance_id': '108716', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+11', 'plan_x': '1813.200000000', 'plan_z': '3164.500000000', 'game_x': '4647.200195312', 'game_y': '0.164000005', 'game_z': '2946.500000000', 'angle_rad': '0.420798882', 'sx': '0.973888913', 'sy': '1.005305052', 'sz': '1.068103470', 'threshold_x': '4644.966291504', 'threshold_z': '2951.491617126', 'outward_x': '-0.408489774', 'outward_z': '0.912762896', 'shell_width': '16.205511515', 'shell_depth': '10.937379533', 'ground_storey_height': '3.610050441', 'upper_storey_height': '3.126498711', 'storeys': '3', 'door_width': '2.200988944', 'door_height': '2.756546452', 'door_local_x': '0.000000000', 'door_local_z': '5.468689767', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=270
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
