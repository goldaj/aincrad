"""E07343 — Maison-atelier de cahiers à couverture barrée et insigne en deux arcs ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E07343', 'entrance_id': '107343', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+10', 'plan_x': '-1221.410000000', 'plan_z': '2922.410000000', 'game_x': '1612.589965820', 'game_y': '0.469999999', 'game_z': '2704.409912109', 'angle_rad': '2.767917654', 'sx': '0.812777804', 'sy': '1.111191034', 'sz': '1.033620705', 'threshold_x': '1610.658127594', 'threshold_z': '2699.482973328', 'outward_x': '-0.365039285', 'outward_z': '-0.930992116', 'shell_width': '13.524622652', 'shell_depth': '10.584276015', 'ground_storey_height': '3.990287004', 'upper_storey_height': '3.455804117', 'storeys': '3', 'door_width': '1.836877836', 'door_height': '3.046885816', 'door_local_x': '0.000000000', 'door_local_z': '5.292138008', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=200
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
