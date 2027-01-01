"""E05763 — Maison-atelier de montage des petites soupières à anse verticale ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E05763', 'entrance_id': '105763', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+09', 'plan_x': '1052.610000000', 'plan_z': '2656.200000000', 'game_x': '3886.610107422', 'game_y': '0.797199965', 'game_z': '2438.199951172', 'angle_rad': '2.986432890', 'sx': '1.211666701', 'sy': '0.964148521', 'sz': '1.118965526', 'threshold_x': '3885.724743500', 'threshold_z': '2432.539672241', 'outward_x': '-0.154537946', 'outward_z': '-0.987986854', 'shell_width': '20.162133911', 'shell_depth': '11.458206988', 'ground_storey_height': '3.886482690', 'upper_storey_height': '2.998501902', 'storeys': '2', 'door_width': '2.738366745', 'door_height': '2.643695246', 'door_local_x': '0.000000000', 'door_local_z': '5.729103494', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=117
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
