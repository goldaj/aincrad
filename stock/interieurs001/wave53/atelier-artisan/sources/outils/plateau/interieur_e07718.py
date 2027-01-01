"""E07718 — Maison-atelier de pots à feuilles en éventail ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E07718', 'entrance_id': '107718', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+10', 'plan_x': '1119.500000000', 'plan_z': '2990.430000000', 'game_x': '3953.500000000', 'game_y': '0.379999995', 'game_z': '2772.429931641', 'angle_rad': '2.939134472', 'sx': '1.072777820', 'sy': '1.040617347', 'sz': '0.914655166', 'threshold_x': '3952.558345184', 'threshold_z': '2767.842546997', 'outward_x': '-0.201077909', 'outward_z': '-0.979575252', 'shell_width': '17.851022933', 'shell_depth': '9.366068900', 'ground_storey_height': '3.984523821', 'upper_storey_height': '3.236319948', 'storeys': '2', 'door_width': '2.424477874', 'door_height': '2.853372765', 'door_local_x': '0.000000000', 'door_local_z': '4.683034450', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=231
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
