"""E08240 — Maison-atelier de plateaux avec coupe et tranche à deux rainures ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E08240', 'entrance_id': '108240', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+11', 'plan_x': '-1029.640000000', 'plan_z': '3086.040000000', 'game_x': '1804.359985352', 'game_y': '0.259999990', 'game_z': '2868.040039062', 'angle_rad': '3.071430415', 'sx': '1.069444449', 'sy': '1.046490550', 'sz': '0.982758600', 'threshold_x': '1804.007237930', 'threshold_z': '2863.020694885', 'outward_x': '-0.070104688', 'outward_z': '-0.997539640', 'shell_width': '17.795555634', 'shell_depth': '10.063448060', 'ground_storey_height': '3.910735186', 'upper_storey_height': '3.254585611', 'storeys': '3', 'door_width': '2.416944455', 'door_height': '2.869477088', 'door_local_x': '0.000000000', 'door_local_z': '5.031724030', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=312
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
