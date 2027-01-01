"""E06043 — Maison-atelier de bourses à poignée torsadée ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E06043', 'entrance_id': '106043', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+09', 'plan_x': '-1565.840000000', 'plan_z': '2702.110000000', 'game_x': '1268.160034180', 'game_y': '0.740000010', 'game_z': '2484.110107422', 'angle_rad': '0.299149420', 'sx': '0.711666682', 'sy': '1.091787934', 'sz': '1.137069018', 'threshold_x': '1266.444308014', 'threshold_z': '2489.673340454', 'outward_x': '-0.294707510', 'outward_z': '0.955587507', 'shell_width': '11.842133592', 'shell_depth': '11.643586741', 'ground_storey_height': '4.180456000', 'upper_storey_height': '3.395460476', 'storeys': '2', 'door_width': '1.608366702', 'door_height': '2.993682516', 'door_local_x': '0.000000000', 'door_local_z': '5.821793370', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=128
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
