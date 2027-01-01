"""E09213 — Maison-atelier de décoration des petits médaillons à épi ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E09213', 'entrance_id': '109213', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+11', 'plan_x': '-975.720000000', 'plan_z': '3237.760000000', 'game_x': '1858.280029297', 'game_y': '0.070960000', 'game_z': '3019.760009766', 'angle_rad': '0.446804276', 'sx': '1.362777796', 'sy': '1.018188953', 'sz': '0.831896564', 'threshold_x': '1856.439642029', 'threshold_z': '3023.601194458', 'outward_x': '-0.432085737', 'outward_z': '0.901832532', 'shell_width': '22.676622518', 'shell_depth': '8.518620813', 'ground_storey_height': '4.104319671', 'upper_storey_height': '3.166567645', 'storeys': '2', 'door_width': '3.079877818', 'door_height': '2.791874110', 'door_local_x': '0.000000000', 'door_local_z': '4.259310406', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=370
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
