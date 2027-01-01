"""E08158 — Maison-atelier de petits gâteaux à trois noix en ligne oblique ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E08158', 'entrance_id': '108158', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+09_+11', 'plan_x': '-294.770000000', 'plan_z': '3071.030000000', 'game_x': '2539.229980469', 'game_y': '0.287880003', 'game_z': '2853.030029297', 'angle_rad': '-2.775422570', 'sx': '0.802222246', 'sy': '1.092764854', 'sz': '0.820689674', 'threshold_x': '2540.734448395', 'threshold_z': '2849.106663208', 'outward_x': '0.358042053', 'outward_z': '-0.933705461', 'shell_width': '13.348978173', 'shell_depth': '8.403862257', 'ground_storey_height': '3.924118592', 'upper_storey_height': '3.398498697', 'storeys': '3', 'door_width': '1.813022276', 'door_height': '2.996361231', 'door_local_x': '0.000000000', 'door_local_z': '4.201931128', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=219
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
