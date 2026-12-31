"""E09300 — Atelier des bougeoirs à feuilles sculptées ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E09300', 'entrance_id': '109300', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+19_+11', 'plan_x': '2281.990000000', 'plan_z': '3251.130000000', 'game_x': '5115.990234375', 'game_y': '0.059999999', 'game_z': '3033.129882812', 'angle_rad': '-0.458847044', 'sx': '0.930000020', 'sy': '1.070197701', 'sz': '1.060344827', 'threshold_x': '5118.394803162', 'threshold_z': '3037.997296448', 'outward_x': '0.442914703', 'outward_z': '0.896563754', 'shell_width': '15.475200331', 'shell_depth': '10.857931027', 'ground_storey_height': '4.097786999', 'upper_storey_height': '3.328314852', 'storeys': '2', 'door_width': '2.101800045', 'door_height': '2.934482097', 'door_local_x': '0.000000000', 'door_local_z': '5.428965513', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=360
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
