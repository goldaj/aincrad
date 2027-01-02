"""E08253 — Maison-atelier de petits étuis à fermoir et bride ondulée ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E08253', 'entrance_id': '108253', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+11', 'plan_x': '2026.210000000', 'plan_z': '3088.890000000', 'game_x': '4860.209960938', 'game_y': '0.259999990', 'game_z': '2870.889892578', 'angle_rad': '-2.647489914', 'sx': '1.293333290', 'sy': '1.140998602', 'sz': '1.069827619', 'threshold_x': '4862.807629089', 'threshold_z': '2866.067515869', 'outward_x': '0.474241899', 'outward_z': '-0.880394583', 'shell_width': '21.521065947', 'shell_depth': '10.955034815', 'ground_storey_height': '4.097325979', 'upper_storey_height': '3.548505652', 'storeys': '3', 'door_width': '2.922933236', 'door_height': '3.128618166', 'door_local_x': '0.000000000', 'door_local_z': '5.477517408', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=239
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
