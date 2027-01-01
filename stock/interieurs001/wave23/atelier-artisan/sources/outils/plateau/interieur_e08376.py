"""E08376 — Maison-atelier des petites galettes à garniture double ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E08376', 'entrance_id': '108376', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+11', 'plan_x': '-1335.130000000', 'plan_z': '3110.240000000', 'game_x': '1498.869995117', 'game_y': '0.239999995', 'game_z': '2892.239990234', 'angle_rad': '3.051882731', 'sx': '0.842777797', 'sy': '0.990395486', 'sz': '1.084482718', 'threshold_x': '1498.372543983', 'threshold_z': '2886.709766846', 'outward_x': '-0.089589642', 'outward_z': '-0.995978763', 'shell_width': '14.023822545', 'shell_depth': '11.105103036', 'ground_storey_height': '3.992284205', 'upper_storey_height': '3.080129963', 'storeys': '2', 'door_width': '1.904677822', 'door_height': '2.715664424', 'door_local_x': '0.000000000', 'door_local_z': '5.552551518', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=232
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
