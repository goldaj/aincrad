"""E09173 — Atelier des médaillons de petites fleurs ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E09173', 'entrance_id': '109173', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+17_+11', 'plan_x': '1746.970000000', 'plan_z': '3232.470000000', 'game_x': '4580.970214844', 'game_y': '0.082120001', 'game_z': '3014.469970703', 'angle_rad': '0.444360866', 'sx': '1.206111068', 'sy': '0.990946352', 'sz': '0.943103426', 'threshold_x': '4578.894453583', 'threshold_z': '3018.829725037', 'outward_x': '-0.429880903', 'outward_z': '0.902885601', 'shell_width': '20.069688177', 'shell_depth': '9.657379077', 'ground_storey_height': '3.794333584', 'upper_storey_height': '3.081843156', 'storeys': '2', 'door_width': '2.725811014', 'door_height': '2.717174899', 'door_local_x': '0.000000000', 'door_local_z': '4.828689539', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=330
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
