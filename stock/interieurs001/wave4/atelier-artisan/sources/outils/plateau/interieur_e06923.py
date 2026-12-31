"""E06923 — Bouteilles de toilette ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E06923', 'entrance_id': '106923', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+10', 'plan_x': '-2160.190000000', 'plan_z': '2848.780000000', 'game_x': '673.809997559', 'game_y': '0.560000002', 'game_z': '2630.780029297', 'angle_rad': '-3.095865029', 'sx': '0.693888914', 'sy': '1.023774862', 'sz': '1.215517242', 'threshold_x': '674.094481907', 'threshold_z': '2624.563086548', 'outward_x': '0.045711690', 'outward_z': '-0.998954674', 'shell_width': '11.546311523', 'shell_depth': '12.446896559', 'ground_storey_height': '3.920033948', 'upper_storey_height': '3.183939822', 'storeys': '2', 'door_width': '1.568188945', 'door_height': '2.807190672', 'door_local_x': '0.000000000', 'door_local_z': '6.223448280', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=168
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
