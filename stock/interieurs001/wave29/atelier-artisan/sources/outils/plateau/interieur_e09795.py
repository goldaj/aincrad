"""E09795 — Maison-atelier de montage des petites boîtes de rangement à poignée basse ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E09795', 'entrance_id': '109795', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+19_+12', 'plan_x': '2096.420000000', 'plan_z': '3321.690000000', 'game_x': '4930.419921875', 'game_y': '-0.024760000', 'game_z': '3103.689941406', 'angle_rad': '-0.464432089', 'sx': '1.422777793', 'sy': '1.034501553', 'sz': '0.861206900', 'threshold_x': '4932.394949646', 'threshold_z': '3107.632261963', 'outward_x': '0.447915118', 'outward_z': '0.894076086', 'shell_width': '23.675022473', 'shell_depth': '8.818758658', 'ground_storey_height': '3.865932302', 'upper_storey_height': '3.217299829', 'storeys': '3', 'door_width': '3.215477812', 'door_height': '2.836603257', 'door_local_x': '0.000000000', 'door_local_z': '4.409379329', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=392
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
