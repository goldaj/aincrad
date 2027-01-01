"""E06161 — Maison-atelier de tasses à anse en S ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E06161', 'entrance_id': '106161', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+09', 'plan_x': '-664.950000000', 'plan_z': '2721.220000000', 'game_x': '2169.050048828', 'game_y': '0.719999969', 'game_z': '2503.219970703', 'angle_rad': '0.408232520', 'sx': '0.891111087', 'sy': '0.973852158', 'sz': '0.963793089', 'threshold_x': '2167.091065063', 'threshold_z': '2507.749083557', 'outward_x': '-0.396987714', 'outward_z': '0.917823924', 'shell_width': '14.828088485', 'shell_depth': '9.869241234', 'ground_storey_height': '3.728879911', 'upper_storey_height': '3.028680210', 'storeys': '2', 'door_width': '2.013911056', 'door_height': '2.670302616', 'door_local_x': '0.000000000', 'door_local_z': '4.934620617', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=127
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
