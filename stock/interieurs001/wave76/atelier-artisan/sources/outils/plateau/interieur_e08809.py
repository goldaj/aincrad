"""E08809 — Maison-atelier de flans ronds à trois fruits ovales sur pâte ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E08809', 'entrance_id': '108809', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+05_+11', 'plan_x': '-1423.250000000', 'plan_z': '3178.760000000', 'game_x': '1410.750000000', 'game_y': '0.149999991', 'game_z': '2960.760009766', 'angle_rad': '2.812249014', 'sx': '0.908888874', 'sy': '1.101585865', 'sz': '0.877586218', 'threshold_x': '1409.296786804', 'threshold_z': '2956.508258362', 'outward_x': '-0.323422014', 'outward_z': '-0.946254829', 'shell_width': '15.123910866', 'shell_depth': '8.986482870', 'ground_storey_height': '3.955794841', 'upper_storey_height': '3.425932040', 'storeys': '3', 'door_width': '2.054088856', 'door_height': '3.020548442', 'door_local_x': '0.000000000', 'door_local_z': '4.493241435', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=288
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
