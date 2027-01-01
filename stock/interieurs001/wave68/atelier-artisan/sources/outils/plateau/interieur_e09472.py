"""E09472 — Maison-atelier de figurines de petits hérissons ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E09472', 'entrance_id': '109472', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+14_+11', 'plan_x': '884.310000000', 'plan_z': '3274.380000000', 'game_x': '3718.310058594', 'game_y': '0.029999999', 'game_z': '3056.379882812', 'angle_rad': '2.642777577', 'sx': '1.245555605', 'sy': '1.122076869', 'sz': '1.266379333', 'threshold_x': '3715.208273926', 'threshold_z': '3050.686079102', 'outward_x': '-0.478385334', 'outward_z': '-0.878150028', 'shell_width': '20.726045269', 'shell_depth': '12.967724369', 'ground_storey_height': '4.029378037', 'upper_storey_height': '3.489659063', 'storeys': '3', 'door_width': '2.814955667', 'door_height': '3.076734775', 'door_local_x': '0.000000000', 'door_local_z': '6.483862184', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=316
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
