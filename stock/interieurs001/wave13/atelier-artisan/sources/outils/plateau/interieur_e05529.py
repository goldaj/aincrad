"""E05529 — Atelier des sonnettes de comptoir ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E05529', 'entrance_id': '105529', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+09', 'plan_x': '1035.910000000', 'plan_z': '2618.100000000', 'game_x': '3869.909912109', 'game_y': '0.839999974', 'game_z': '2400.100097656', 'angle_rad': '-0.080808740', 'sx': '1.370555611', 'sy': '1.026433587', 'sz': '1.080172393', 'threshold_x': '3870.356337242', 'threshold_z': '2405.612532959', 'outward_x': '0.080720822', 'outward_z': '0.996736750', 'shell_width': '22.806045361', 'shell_depth': '11.060965304', 'ground_storey_height': '3.685923011', 'upper_storey_height': '3.192208456', 'storeys': '3', 'door_width': '3.097455680', 'door_height': '2.814480896', 'door_local_x': '0.000000000', 'door_local_z': '5.530482652', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=33
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
