"""E08237 — Maison-atelier de présentation des jeunes pousses sur petite soucoupe ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E08237', 'entrance_id': '108237', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+14_+11', 'plan_x': '810.530000000', 'plan_z': '3085.270000000', 'game_x': '3644.530029297', 'game_y': '0.260919988', 'game_z': '2867.270019531', 'angle_rad': '2.929011544', 'sx': '1.097777771', 'sy': '1.060157418', 'sz': '0.973275848', 'threshold_x': '3643.478661652', 'threshold_z': '2862.399020386', 'outward_x': '-0.210983608', 'outward_z': '-0.977489600', 'shell_width': '18.267022109', 'shell_depth': '9.966344686', 'ground_storey_height': '4.059342754', 'upper_storey_height': '3.297089571', 'storeys': '2', 'door_width': '2.480977762', 'door_height': '2.906951641', 'door_local_x': '0.000000000', 'door_local_z': '4.983172343', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=254
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
