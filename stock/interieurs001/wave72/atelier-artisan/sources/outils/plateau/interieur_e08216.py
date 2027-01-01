"""E08216 — Maison-atelier de pots à deux tiges de longueurs différentes ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E08216', 'entrance_id': '108216', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+11', 'plan_x': '-2116.850000000', 'plan_z': '3081.910000000', 'game_x': '717.150024414', 'game_y': '0.269999981', 'game_z': '2863.909912109', 'angle_rad': '0.004712389', 'sx': '0.806111107', 'sy': '1.084733009', 'sz': '0.935344829', 'threshold_x': '717.127457030', 'threshold_z': '2868.698824463', 'outward_x': '-0.004712372', 'outward_z': '0.999988897', 'shell_width': '13.413688822', 'shell_depth': '9.577931054', 'ground_storey_height': '3.895276237', 'upper_storey_height': '3.373519659', 'storeys': '3', 'door_width': '1.821811102', 'door_height': '2.974337912', 'door_local_x': '0.000000000', 'door_local_z': '4.788965527', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=244
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
