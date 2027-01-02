"""E07901 — Maison-atelier de pains ovales à deux grains sur deux lignes obliques ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E07901', 'entrance_id': '107901', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+10', 'plan_x': '-921.110000000', 'plan_z': '3024.140000000', 'game_x': '1912.890014648', 'game_y': '0.340000004', 'game_z': '2806.139892578', 'angle_rad': '-0.063879046', 'sx': '1.023888933', 'sy': '0.971084893', 'sz': '1.125862071', 'threshold_x': '1913.257989540', 'threshold_z': '2811.892549438', 'outward_x': '0.063835611', 'outward_z': '0.997960427', 'shell_width': '17.037511845', 'shell_depth': '11.528827603', 'ground_storey_height': '3.487165850', 'upper_storey_height': '3.020074016', 'storeys': '3', 'door_width': '2.313988989', 'door_height': '2.662714776', 'door_local_x': '0.000000000', 'door_local_z': '5.764413801', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=242
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
