"""E08103 — Atelier des biscuits à petites alvéoles ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E08103', 'entrance_id': '108103', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+11', 'plan_x': '2168.990000000', 'plan_z': '3061.750000000', 'game_x': '5002.990234375', 'game_y': '0.299999982', 'game_z': '2843.750000000', 'angle_rad': '2.632131037', 'sx': '1.216111105', 'sy': '1.108500838', 'sz': '1.184482792', 'threshold_x': '5000.032508240', 'threshold_z': '2838.455602417', 'outward_x': '-0.487707305', 'outward_z': '-0.873007208', 'shell_width': '20.236088795', 'shell_depth': '12.129103785', 'ground_storey_height': '4.142467633', 'upper_storey_height': '3.447437607', 'storeys': '3', 'door_width': '2.748411098', 'door_height': '3.039509299', 'door_local_x': '0.000000000', 'door_local_z': '6.064551893', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=261
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
