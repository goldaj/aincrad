"""E08299 — Maison-atelier de préparation des petites tartelettes à deux fruits ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E08299', 'entrance_id': '108299', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+11', 'plan_x': '1839.370000000', 'plan_z': '3096.990000000', 'game_x': '4673.370117188', 'game_y': '0.250000000', 'game_z': '2878.989990234', 'angle_rad': '0.481012719', 'sx': '1.416666701', 'sy': '0.959619701', 'sz': '1.149137969', 'threshold_x': '4670.647915649', 'threshold_z': '2884.205947266', 'outward_x': '-0.462677215', 'outward_z': '0.886526816', 'shell_width': '23.573333906', 'shell_depth': '11.767172807', 'ground_storey_height': '3.868227014', 'upper_storey_height': '2.984417270', 'storeys': '2', 'door_width': '3.201666745', 'door_height': '2.631277220', 'door_local_x': '0.000000000', 'door_local_z': '5.883586403', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=263
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
