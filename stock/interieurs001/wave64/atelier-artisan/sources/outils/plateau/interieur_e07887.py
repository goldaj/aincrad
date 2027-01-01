"""E07887 — Maison-atelier de pains ovales à deux entailles décalées ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E07887', 'entrance_id': '107887', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+10', 'plan_x': '-1082.370000000', 'plan_z': '3022.370000000', 'game_x': '1751.630004883', 'game_y': '0.342519999', 'game_z': '2804.370117188', 'angle_rad': '-0.071209436', 'sx': '0.813888885', 'sy': '1.080618143', 'sz': '1.133620634', 'threshold_x': '1752.042965050', 'threshold_z': '2810.159545288', 'outward_x': '0.071149270', 'outward_z': '0.997465679', 'shell_width': '13.543111039', 'shell_depth': '11.608275295', 'ground_storey_height': '4.038270001', 'upper_storey_height': '3.360722425', 'storeys': '3', 'door_width': '1.839388879', 'door_height': '2.963054948', 'door_local_x': '0.000000000', 'door_local_z': '5.804137648', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=228
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
