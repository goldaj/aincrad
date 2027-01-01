"""E07278 — Maison-atelier de pots à deux tiges pendantes ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E07278', 'entrance_id': '107278', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+10', 'plan_x': '896.190000000', 'plan_z': '2912.030000000', 'game_x': '3730.189941406', 'game_y': '0.479999989', 'game_z': '2694.030029297', 'angle_rad': '2.604205773', 'sx': '1.161666642', 'sy': '1.044166565', 'sz': '0.981034474', 'threshold_x': '3727.618756104', 'threshold_z': '2689.715113831', 'outward_x': '-0.511892944', 'outward_z': '-0.859049250', 'shell_width': '19.330132926', 'shell_depth': '10.045793018', 'ground_storey_height': '3.902050453', 'upper_storey_height': '3.247358017', 'storeys': '3', 'door_width': '2.625366611', 'door_height': '2.863104721', 'door_local_x': '0.000000000', 'door_local_z': '5.022896509', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=179
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
