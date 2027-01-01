"""E07631 — Maison-atelier de treillis à nervures en deux arcs opposés ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E07631', 'entrance_id': '107631', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+10', 'plan_x': '-2333.640000000', 'plan_z': '2972.190000000', 'game_x': '500.359985352', 'game_y': '0.409999996', 'game_z': '2754.189941406', 'angle_rad': '0.030194196', 'sx': '1.086666702', 'sy': '1.023723125', 'sz': '1.168965539', 'threshold_x': '500.179297428', 'threshold_z': '2760.172316895', 'outward_x': '-0.030189609', 'outward_z': '0.999544190', 'shell_width': '18.082133926', 'shell_depth': '11.970207117', 'ground_storey_height': '3.676189744', 'upper_storey_height': '3.183778920', 'storeys': '3', 'door_width': '2.455866747', 'door_height': '2.807048810', 'door_local_x': '0.000000000', 'door_local_z': '5.985103559', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=252
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
