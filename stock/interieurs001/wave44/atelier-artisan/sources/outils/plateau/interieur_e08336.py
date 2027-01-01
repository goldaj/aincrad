"""E08336 — Maison-atelier de présentation des plats à pain et tranche de fromage ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E08336', 'entrance_id': '108336', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+17_+11', 'plan_x': '1582.020000000', 'plan_z': '3104.050000000', 'game_x': '4416.020019531', 'game_y': '0.245800003', 'game_z': '2886.050048828', 'angle_rad': '2.853613329', 'sx': '0.755000001', 'sy': '1.056458950', 'sz': '0.863793088', 'threshold_x': '4414.763927383', 'threshold_z': '2881.809552917', 'outward_x': '-0.284015343', 'outward_z': '-0.958819736', 'shell_width': '12.563200016', 'shell_depth': '8.845241218', 'ground_storey_height': '3.793744090', 'upper_storey_height': '3.285587335', 'storeys': '3', 'door_width': '1.706300002', 'door_height': '2.896810441', 'door_local_x': '0.000000000', 'door_local_z': '4.422620609', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=311
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
