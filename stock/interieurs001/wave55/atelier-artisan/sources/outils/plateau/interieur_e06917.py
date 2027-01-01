"""E06917 — Maison-atelier de cadres à tissage à deux bandes parallèles ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E06917', 'entrance_id': '106917', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+10', 'plan_x': '-1952.990000000', 'plan_z': '2848.020000000', 'game_x': '881.010009766', 'game_y': '0.560000002', 'game_z': '2630.020019531', 'angle_rad': '-0.198269408', 'sx': '1.073888883', 'sy': '1.023447394', 'sz': '1.075862066', 'threshold_x': '882.095018158', 'threshold_z': '2635.420517578', 'outward_x': '0.196972939', 'outward_z': '0.980408926', 'shell_width': '17.869511021', 'shell_depth': '11.016827559', 'ground_storey_height': '3.918780073', 'upper_storey_height': '3.182921396', 'storeys': '2', 'door_width': '2.426988877', 'door_height': '2.806292755', 'door_local_x': '0.000000000', 'door_local_z': '5.508413779', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=140
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
