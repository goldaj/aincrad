"""E09164 — Maison-atelier de boîtes à laine et petit étui de rangement ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E09164', 'entrance_id': '109164', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+11', 'plan_x': '-1558.660000000', 'plan_z': '3231.510000000', 'game_x': '1275.339965820', 'game_y': '0.085960001', 'game_z': '3013.510009766', 'angle_rad': '0.142767927', 'sx': '0.866666684', 'sy': '0.991468370', 'sz': '1.036206862', 'threshold_x': '1274.585098267', 'threshold_z': '3018.761411743', 'outward_x': '-0.142283423', 'outward_z': '0.989825958', 'shell_width': '14.421333617', 'shell_depth': '10.610758268', 'ground_storey_height': '3.705117299', 'upper_storey_height': '3.083466631', 'storeys': '3', 'door_width': '1.958666705', 'door_height': '2.718606270', 'door_local_x': '0.000000000', 'door_local_z': '5.305379134', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=332
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
