"""E06578 — Petites boîtes à cendres ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E06578', 'entrance_id': '106578', 'model': 'Rue6', 'bank': 'ville', 'role_hint': 'Cuivre', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+10', 'plan_x': '-1105.620000000', 'plan_z': '2789.970000000', 'game_x': '1728.380004883', 'game_y': '0.629999995', 'game_z': '2571.969970703', 'angle_rad': '-2.665990448', 'sx': '0.970000017', 'sy': '1.051316857', 'sz': '1.006034464', 'threshold_x': '1730.738466034', 'threshold_z': '2567.390735474', 'outward_x': '0.457873902', 'outward_z': '-0.889017148', 'shell_width': '16.140800285', 'shell_depth': '10.301792910', 'ground_storey_height': '3.935078997', 'upper_storey_height': '3.269595426', 'storeys': '3', 'door_width': '2.092290037', 'door_height': '2.805964692', 'door_local_x': '0.000000000', 'door_local_z': '5.150896455', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=178
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
