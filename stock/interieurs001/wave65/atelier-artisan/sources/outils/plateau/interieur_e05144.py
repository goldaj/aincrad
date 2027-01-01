"""E05144 — Maison-atelier de montage de petites tables à pied cruciforme ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E05144', 'entrance_id': '105144', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+09', 'plan_x': '-1239.230000000', 'plan_z': '2556.620000000', 'game_x': '1594.770019531', 'game_y': '0.919999957', 'game_z': '2338.620117188', 'angle_rad': '2.468070074', 'sx': '0.816666686', 'sy': '1.002444625', 'sz': '0.962068941', 'threshold_x': '1591.697589722', 'threshold_z': '2334.769972839', 'outward_x': '-0.623743203', 'outward_z': '-0.781629335', 'shell_width': '13.589333656', 'shell_depth': '9.851585951', 'ground_storey_height': '3.599778648', 'upper_storey_height': '3.117602783', 'storeys': '3', 'door_width': '1.845666710', 'door_height': '2.748703161', 'door_local_x': '0.000000000', 'door_local_z': '4.925792975', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=3
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
