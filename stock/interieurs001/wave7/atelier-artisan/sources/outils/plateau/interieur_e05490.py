"""E05490 — Cartons colorés pour couvertures ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E05490', 'entrance_id': '105490', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+09', 'plan_x': '642.810000000', 'plan_z': '2612.160000000', 'game_x': '3476.810058594', 'game_y': '0.853359938', 'game_z': '2394.159912109', 'angle_rad': '0.646469950', 'sx': '1.384999979', 'sy': '1.063575387', 'sz': '1.252586187', 'threshold_x': '3472.946898804', 'threshold_z': '2399.279058533', 'outward_x': '-0.602372425', 'outward_z': '0.798215173', 'shell_width': '23.046399646', 'shell_depth': '12.826482552', 'ground_storey_height': '3.819299215', 'upper_storey_height': '3.307719454', 'storeys': '3', 'door_width': '3.130099952', 'door_height': '2.916323711', 'door_local_x': '0.000000000', 'door_local_z': '6.413241276', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=80
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
