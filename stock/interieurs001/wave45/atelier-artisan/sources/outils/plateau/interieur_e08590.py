"""E08590 — Maison-atelier de présentation des petits plats à gâteau coupé et coupe ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E08590', 'entrance_id': '108590', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+17_+11', 'plan_x': '1679.610000000', 'plan_z': '3144.770000000', 'game_x': '4513.609863281', 'game_y': '0.192919999', 'game_z': '2926.770019531', 'angle_rad': '-2.741737705', 'sx': '1.114444393', 'sy': '1.018821478', 'sz': '1.108620699', 'threshold_x': '4515.819497070', 'threshold_z': '2921.541629639', 'outward_x': '0.389284737', 'outward_z': '-0.921117470', 'shell_width': '18.544354696', 'shell_depth': '11.352275957', 'ground_storey_height': '3.901067439', 'upper_storey_height': '3.168534796', 'storeys': '2', 'door_width': '2.518644328', 'door_height': '2.793608492', 'door_local_x': '0.000000000', 'door_local_z': '5.676137978', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=274
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
