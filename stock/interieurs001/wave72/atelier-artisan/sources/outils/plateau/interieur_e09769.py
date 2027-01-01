"""E09769 — Maison-atelier de plateaux de collation avec coupe et une poire ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E09769', 'entrance_id': '109769', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+12', 'plan_x': '-1621.480000000', 'plan_z': '3317.940000000', 'game_x': '1212.520019531', 'game_y': '-0.020000000', 'game_z': '3099.939941406', 'angle_rad': '2.819404870', 'sx': '1.316666616', 'sy': '1.022720814', 'sz': '1.226724112', 'threshold_x': '1210.531242371', 'threshold_z': '3093.982294312', 'outward_x': '-0.316642528', 'outward_z': '-0.948544943', 'shell_width': '21.909332484', 'shell_depth': '12.561654907', 'ground_storey_height': '3.672590442', 'upper_storey_height': '3.180661731', 'storeys': '3', 'door_width': '2.975666551', 'door_height': '2.804300471', 'door_local_x': '0.000000000', 'door_local_z': '6.280827453', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=377
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
