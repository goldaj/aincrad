"""E05550 — Petits outils pour rempoter ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E05550', 'entrance_id': '105550', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+09', 'plan_x': '-764.960000000', 'plan_z': '2620.460000000', 'game_x': '2069.040039062', 'game_y': '0.839999974', 'game_z': '2402.459960938', 'angle_rad': '0.379260048', 'sx': '1.010555552', 'sy': '1.160200477', 'sz': '1.062068965', 'threshold_x': '2067.026787567', 'threshold_z': '2407.511338196', 'outward_x': '-0.370233201', 'outward_z': '0.928938845', 'shell_width': '16.815644378', 'shell_depth': '10.875586198', 'ground_storey_height': '4.166279912', 'upper_storey_height': '3.608223482', 'storeys': '3', 'door_width': '2.283855547', 'door_height': '3.181269707', 'door_local_x': '0.000000000', 'door_local_z': '5.437793099', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=76
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
