"""E08668 — Maison-atelier de petits étuis à bride à trois passants ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E08668', 'entrance_id': '108668', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+12_+11', 'plan_x': '346.200000000', 'plan_z': '3157.500000000', 'game_x': '3180.199951172', 'game_y': '0.172000006', 'game_z': '2939.500000000', 'angle_rad': '-2.826211667', 'sx': '1.245000015', 'sy': '0.927388370', 'sz': '1.125862107', 'threshold_x': '3181.987949524', 'threshold_z': '2934.019896851', 'outward_x': '0.310178690', 'outward_z': '-0.950678274', 'shell_width': '20.716800250', 'shell_depth': '11.528827978', 'ground_storey_height': '3.465650339', 'upper_storey_height': '2.884177831', 'storeys': '3', 'door_width': '2.813700034', 'door_height': '2.542898911', 'door_local_x': '0.000000000', 'door_local_z': '5.764413989', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=266
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
