"""E07697 — Maison-atelier de montage des chevalets de notes courts ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E07697', 'entrance_id': '107697', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+10', 'plan_x': '-1071.250000000', 'plan_z': '2984.770000000', 'game_x': '1762.750000000', 'game_y': '0.389999986', 'game_z': '2766.770019531', 'angle_rad': '2.809281950', 'sx': '0.877777785', 'sy': '1.030288100', 'sz': '1.126724081', 'threshold_x': '1760.868045959', 'threshold_z': '2761.316798706', 'outward_x': '-0.326228184', 'outward_z': '-0.945291051', 'shell_width': '14.606222340', 'shell_depth': '11.537654593', 'ground_storey_height': '3.850186631', 'upper_storey_height': '3.204195992', 'storeys': '3', 'door_width': '1.983777794', 'door_height': '2.825049971', 'door_local_x': '0.000000000', 'door_local_z': '5.768827297', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=188
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
