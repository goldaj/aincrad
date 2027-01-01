"""E06991 — Maison-atelier de montage des petits carnets à trois marques de page ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E06991', 'entrance_id': '106991', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+06_+10', 'plan_x': '-1059.040000000', 'plan_z': '2860.870000000', 'game_x': '1774.959960938', 'game_y': '0.548520029', 'game_z': '2642.870117188', 'angle_rad': '2.808234777', 'sx': '1.107777832', 'sy': '0.974332750', 'sz': '0.990517242', 'threshold_x': '1773.300492249', 'threshold_z': '2638.077857666', 'outward_x': '-0.327217889', 'outward_z': '-0.944948916', 'shell_width': '18.433423119', 'shell_depth': '10.142896559', 'ground_storey_height': '3.730720099', 'upper_storey_height': '3.030174852', 'storeys': '2', 'door_width': '2.503577900', 'door_height': '2.671620400', 'door_local_x': '0.000000000', 'door_local_z': '5.071448279', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=139
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
