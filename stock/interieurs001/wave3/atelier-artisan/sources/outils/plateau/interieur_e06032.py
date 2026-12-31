"""E06032 — Gourdes des marcheurs ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E06032', 'entrance_id': '106032', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+17_+09', 'plan_x': '1525.670000000', 'plan_z': '2700.130000000', 'game_x': '4359.669921875', 'game_y': '0.740000010', 'game_z': '2482.129882812', 'angle_rad': '2.804045975', 'sx': '1.223333294', 'sy': '1.072303176', 'sz': '0.843103447', 'threshold_x': '4358.240349884', 'threshold_z': '2478.056784058', 'outward_x': '-0.331173210', 'outward_z': '-0.943569979', 'shell_width': '20.356266017', 'shell_depth': '8.633379302', 'ground_storey_height': '3.850640705', 'upper_storey_height': '3.334862877', 'storeys': '3', 'door_width': '2.764733245', 'door_height': '2.940255308', 'door_local_x': '0.000000000', 'door_local_z': '4.316689651', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=84
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
