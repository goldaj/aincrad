"""E06548 — Atelier des pots à collerettes ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E06548', 'entrance_id': '106548', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+10', 'plan_x': '-1565.080000000', 'plan_z': '2785.750000000', 'game_x': '1268.920043945', 'game_y': '0.629999995', 'game_z': '2567.750000000', 'angle_rad': '0.357792502', 'sx': '1.201111062', 'sy': '1.041691422', 'sz': '0.881896536', 'threshold_x': '1267.338748932', 'threshold_z': '2571.979365540', 'outward_x': '-0.350207386', 'outward_z': '0.936672188', 'shell_width': '19.986488075', 'shell_depth': '9.030620529', 'ground_storey_height': '3.988636457', 'upper_storey_height': '3.239660324', 'storeys': '2', 'door_width': '2.714511001', 'door_height': '2.856317880', 'door_local_x': '0.000000000', 'door_local_z': '4.515310265', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=126
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
