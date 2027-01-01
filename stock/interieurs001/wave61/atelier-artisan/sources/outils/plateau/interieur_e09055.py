"""E09055 — Maison-atelier de pendentifs à double ovale ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E09055', 'entrance_id': '109055', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+20_+11', 'plan_x': '2368.600000000', 'plan_z': '3215.600000000', 'game_x': '5202.600097656', 'game_y': '0.099999994', 'game_z': '2997.600097656', 'angle_rad': '-2.522698914', 'sx': '0.948333323', 'sy': '0.999564886', 'sz': '1.006896524', 'threshold_x': '5205.590870667', 'threshold_z': '2993.400990601', 'outward_x': '0.580134444', 'outward_z': '-0.814520735', 'shell_width': '15.780266503', 'shell_depth': '10.310620401', 'ground_storey_height': '3.589437506', 'upper_storey_height': '3.108646796', 'storeys': '3', 'door_width': '2.143233311', 'door_height': '2.740806918', 'door_local_x': '0.000000000', 'door_local_z': '5.155310201', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=298
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
