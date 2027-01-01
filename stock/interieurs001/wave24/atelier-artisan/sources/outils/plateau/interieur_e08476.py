"""E08476 — Maison-atelier des couvertures de cuir à couture frontale ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E08476', 'entrance_id': '108476', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+11', 'plan_x': '-2203.420000000', 'plan_z': '3127.250000000', 'game_x': '630.580017090', 'game_y': '0.209999993', 'game_z': '2909.250000000', 'angle_rad': '0.394968016', 'sx': '1.429999970', 'sy': '1.016990066', 'sz': '1.248275863', 'threshold_x': '628.120830383', 'threshold_z': '2915.149108887', 'outward_x': '-0.384778668', 'outward_z': '0.923008871', 'shell_width': '23.795199500', 'shell_depth': '12.782344842', 'ground_storey_height': '3.894054961', 'upper_storey_height': '3.162839104', 'storeys': '2', 'door_width': '3.231799932', 'door_height': '2.788586760', 'door_local_x': '0.000000000', 'door_local_z': '6.391172421', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=268
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
