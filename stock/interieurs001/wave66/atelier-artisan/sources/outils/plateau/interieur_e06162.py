"""E06162 — Maison-atelier de tasses à deux anses saillantes ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E06162', 'entrance_id': '106162', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+09', 'plan_x': '2207.510000000', 'plan_z': '2721.280000000', 'game_x': '5041.509765625', 'game_y': '0.719999969', 'game_z': '2503.280029297', 'angle_rad': '-2.897595618', 'sx': '1.199999994', 'sy': '1.030916572', 'sz': '1.073275855', 'threshold_x': '5042.837306824', 'threshold_z': '2497.947623291', 'outward_x': '0.241583190', 'outward_z': '-0.970380112', 'shell_width': '19.967999901', 'shell_depth': '10.990344753', 'ground_storey_height': '3.702021409', 'upper_storey_height': '3.206150538', 'storeys': '3', 'door_width': '2.711999987', 'door_height': '2.826773239', 'door_local_x': '0.000000000', 'door_local_z': '5.495172376', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=128
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
