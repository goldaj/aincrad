"""E08020 — Maison-atelier de petits gâteaux à trois boules de crème ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E08020', 'entrance_id': '108020', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+11', 'plan_x': '-1839.580000000', 'plan_z': '3046.770000000', 'game_x': '994.419982910', 'game_y': '0.310000002', 'game_z': '2828.770019531', 'angle_rad': '-2.526015040', 'sx': '0.922777801', 'sy': '1.000163317', 'sz': '1.160344820', 'threshold_x': '997.850475769', 'threshold_z': '2823.919577332', 'outward_x': '0.577430205', 'outward_z': '-0.816440052', 'shell_width': '15.355022615', 'shell_depth': '11.881930952', 'ground_storey_height': '3.591586470', 'upper_storey_height': '3.110507915', 'storeys': '3', 'door_width': '2.085477831', 'door_height': '2.742447814', 'door_local_x': '0.000000000', 'door_local_z': '5.940965476', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=275
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
