"""E06728 — Maison-atelier de cadres à tissage à cinq branches ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E06728', 'entrance_id': '106728', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+10', 'plan_x': '-1206.570000000', 'plan_z': '2814.740000000', 'game_x': '1627.430053711', 'game_y': '0.603039980', 'game_z': '2596.739990234', 'angle_rad': '-0.411025038', 'sx': '1.168333332', 'sy': '1.020955086', 'sz': '0.949137934', 'threshold_x': '1629.371697540', 'threshold_z': '2601.194830017', 'outward_x': '0.399549202', 'outward_z': '0.916711751', 'shell_width': '19.441066638', 'shell_depth': '9.719172444', 'ground_storey_height': '3.666249713', 'upper_storey_height': '3.175170317', 'storeys': '3', 'door_width': '2.640433329', 'door_height': '2.799458845', 'door_local_x': '0.000000000', 'door_local_z': '4.859586222', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=145
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
