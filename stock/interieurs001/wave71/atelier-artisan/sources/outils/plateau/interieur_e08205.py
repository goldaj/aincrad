"""E08205 — Maison-atelier de plateaux avec coupe et tranche carrée ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E08205', 'entrance_id': '108205', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+11', 'plan_x': '835.720000000', 'plan_z': '3080.880000000', 'game_x': '3669.719970703', 'game_y': '0.269999981', 'game_z': '2862.879882812', 'angle_rad': '3.000046448', 'sx': '1.308333323', 'sy': '0.949299634', 'sz': '1.178448295', 'threshold_x': '3668.868778687', 'threshold_z': '2856.906569824', 'outward_x': '-0.141074025', 'outward_z': '-0.989999050', 'shell_width': '21.770666489', 'shell_depth': '12.067310538', 'ground_storey_height': '3.408934984', 'upper_storey_height': '2.952321860', 'storeys': '3', 'door_width': '2.956833309', 'door_height': '2.602979595', 'door_local_x': '0.000000000', 'door_local_z': '6.033655269', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=277
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
