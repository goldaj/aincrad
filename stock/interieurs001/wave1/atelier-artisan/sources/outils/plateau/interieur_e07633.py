"""E07633 — Lettres du crépuscule ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E07633', 'entrance_id': '107633', 'model': 'Rue4', 'bank': 'ville', 'role_hint': 'Livre', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+09_+10', 'plan_x': '-526.040000000', 'plan_z': '2972.590000000', 'game_x': '2307.959960938', 'game_y': '0.409999996', 'game_z': '2754.590087891', 'angle_rad': '0.314682882', 'sx': '1.195555514', 'sy': '0.938896954', 'sz': '1.062931062', 'threshold_x': '2306.275516663', 'threshold_z': '2759.765053101', 'outward_x': '-0.309514941', 'outward_z': '0.950894580', 'shell_width': '19.894043750', 'shell_depth': '10.884414075', 'ground_storey_height': '3.713337453', 'upper_storey_height': '2.919969527', 'storeys': '2', 'door_width': '2.221342145', 'door_height': '2.505915970', 'door_local_x': '0.000000000', 'door_local_z': '5.442207038', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=221
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
