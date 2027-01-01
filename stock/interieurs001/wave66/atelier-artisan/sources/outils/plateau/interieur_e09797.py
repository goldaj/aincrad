"""E09797 — Maison-atelier de plateaux de collation avec deux tasses ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E09797', 'entrance_id': '109797', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+21_+12', 'plan_x': '2589.370000000', 'plan_z': '3322.230000000', 'game_x': '5423.370117188', 'game_y': '-0.026919998', 'game_z': '3104.229980469', 'angle_rad': '0.616275781', 'sx': '1.246666660', 'sy': '1.160290956', 'sz': '1.223275877', 'threshold_x': '5419.750003052', 'threshold_z': '3109.340959167', 'outward_x': '-0.578000077', 'outward_z': '0.816036709', 'shell_width': '20.744533222', 'shell_depth': '12.526344976', 'ground_storey_height': '4.166604825', 'upper_storey_height': '3.608504875', 'storeys': '3', 'door_width': '2.817466651', 'door_height': '3.181517803', 'door_local_x': '0.000000000', 'door_local_z': '6.263172488', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=308
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
