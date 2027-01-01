"""E06631 — Maison-atelier de montage des carnets à trois onglets ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E06631', 'entrance_id': '106631', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+10', 'plan_x': '-2378.090000000', 'plan_z': '2799.270000000', 'game_x': '455.910003662', 'game_y': '0.620000005', 'game_z': '2581.270019531', 'angle_rad': '-2.532472770', 'sx': '0.791666682', 'sy': '0.980223775', 'sz': '0.957758587', 'threshold_x': '458.715649109', 'threshold_z': '2577.248221130', 'outward_x': '0.572145853', 'outward_z': '-0.820151890', 'shell_width': '13.173333587', 'shell_depth': '9.807447935', 'ground_storey_height': '3.663096247', 'upper_storey_height': '3.048495940', 'storeys': '3', 'door_width': '1.789166701', 'door_height': '2.687773591', 'door_local_x': '0.000000000', 'door_local_z': '4.903723968', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=167
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
