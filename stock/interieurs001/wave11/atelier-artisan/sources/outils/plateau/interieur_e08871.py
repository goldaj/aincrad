"""E08871 — Atelier des étuis à couverts cousus ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E08871', 'entrance_id': '108871', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+11', 'plan_x': '-2283.710000000', 'plan_z': '3188.390000000', 'game_x': '550.289978027', 'game_y': '0.140000001', 'game_z': '2970.389892578', 'angle_rad': '0.343131758', 'sx': '1.191666617', 'sy': '1.078622341', 'sz': '1.256034434', 'threshold_x': '548.126380615', 'threshold_z': '2976.445903931', 'outward_x': '-0.336437931', 'outward_z': '0.941705643', 'shell_width': '19.829332503', 'shell_depth': '12.861792607', 'ground_storey_height': '4.030811689', 'upper_storey_height': '3.354515481', 'storeys': '3', 'door_width': '2.693166554', 'door_height': '2.957582459', 'door_local_x': '0.000000000', 'door_local_z': '6.430896303', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=275
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
