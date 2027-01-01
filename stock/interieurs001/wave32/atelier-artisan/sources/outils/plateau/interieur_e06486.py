"""E06486 — Maison-atelier de montage des pelotes de laine avec cadre ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E06486', 'entrance_id': '106486', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+09', 'plan_x': '-2191.690000000', 'plan_z': '2775.190000000', 'game_x': '642.309997559', 'game_y': '0.649999976', 'game_z': '2557.189941406', 'angle_rad': '0.302989173', 'sx': '0.817777764', 'sy': '0.993567169', 'sz': '0.869827605', 'threshold_x': '640.981181488', 'threshold_z': '2561.440596008', 'outward_x': '-0.298374548', 'outward_z': '0.954448861', 'shell_width': '13.607821985', 'shell_depth': '8.907034679', 'ground_storey_height': '3.567899703', 'upper_storey_height': '3.089993895', 'storeys': '3', 'door_width': '1.848177746', 'door_height': '2.724361177', 'door_local_x': '0.000000000', 'door_local_z': '4.453517340', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=205
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
