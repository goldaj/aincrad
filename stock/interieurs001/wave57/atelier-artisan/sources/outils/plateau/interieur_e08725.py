"""E08725 — Maison-atelier de pochettes à insert en demi-cercle ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E08725', 'entrance_id': '108725', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+11', 'plan_x': '-2060.090000000', 'plan_z': '3166.550000000', 'game_x': '773.909973145', 'game_y': '0.159999996', 'game_z': '2948.550048828', 'angle_rad': '2.593210193', 'sx': '0.805555564', 'sy': '1.027483225', 'sz': '0.983620683', 'threshold_x': '771.284596558', 'threshold_z': '2944.252365417', 'outward_x': '-0.521307554', 'outward_z': '-0.853368874', 'shell_width': '13.404444582', 'shell_depth': '10.072275795', 'ground_storey_height': '3.839704811', 'upper_storey_height': '3.195472829', 'storeys': '3', 'door_width': '1.820555574', 'door_height': '2.817359003', 'door_local_x': '0.000000000', 'door_local_z': '5.036137897', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=334
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
