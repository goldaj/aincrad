"""E09511 — Maison-atelier de montage des petits porte-linges en H avec barres hautes ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E09511', 'entrance_id': '109511', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+11', 'plan_x': '-1311.980000000', 'plan_z': '3280.270000000', 'game_x': '1522.020019531', 'game_y': '0.020000000', 'game_z': '3062.270019531', 'angle_rad': '-0.278729076', 'sx': '0.897777776', 'sy': '1.097495198', 'sz': '0.956034482', 'threshold_x': '1523.366772003', 'threshold_z': '3066.976001892', 'outward_x': '0.275133997', 'outward_z': '0.961405889', 'shell_width': '14.939022192', 'shell_depth': '9.789793093', 'ground_storey_height': '3.941105257', 'upper_storey_height': '3.413210067', 'storeys': '3', 'door_width': '2.028977774', 'door_height': '3.009331834', 'door_local_x': '0.000000000', 'door_local_z': '4.894896547', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=302
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
