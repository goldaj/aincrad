"""E05635 — Maison-atelier de supports pour coupelles suspendues ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E05635', 'entrance_id': '105635', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+09', 'plan_x': '-505.370000000', 'plan_z': '2634.740000000', 'game_x': '2328.629882812', 'game_y': '0.823040009', 'game_z': '2416.739990234', 'angle_rad': '0.584336231', 'sx': '0.951666675', 'sy': '0.996295810', 'sz': '1.146551737', 'threshold_x': '2325.391531372', 'threshold_z': '2421.636318359', 'outward_x': '-0.551645868', 'outward_z': '0.834078435', 'shell_width': '15.835733465', 'shell_depth': '11.740689785', 'ground_storey_height': '3.723157441', 'upper_storey_height': '3.098479968', 'storeys': '3', 'door_width': '2.150766684', 'door_height': '2.731843110', 'door_local_x': '0.000000000', 'door_local_z': '5.870344893', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=42
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
