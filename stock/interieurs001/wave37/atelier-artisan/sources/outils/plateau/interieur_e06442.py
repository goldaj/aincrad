"""E06442 — Maison-atelier de décoration des petits pots à cannelures prononcées ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E06442', 'entrance_id': '106442', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+04_+09', 'plan_x': '-1554.930000000', 'plan_z': '2767.750000000', 'game_x': '1279.069946289', 'game_y': '0.659999967', 'game_z': '2549.750000000', 'angle_rad': '-2.792701337', 'sx': '1.231111119', 'sy': '0.964801133', 'sz': '1.119827570', 'threshold_x': '1281.029984283', 'threshold_z': '2544.361914063', 'outward_x': '0.341856130', 'outward_z': '-0.939752300', 'shell_width': '20.485689027', 'shell_depth': '11.467034317', 'ground_storey_height': '3.889113366', 'upper_storey_height': '3.000531523', 'storeys': '2', 'door_width': '2.782311130', 'door_height': '2.645484706', 'door_local_x': '0.000000000', 'door_local_z': '5.733517159', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=128
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
