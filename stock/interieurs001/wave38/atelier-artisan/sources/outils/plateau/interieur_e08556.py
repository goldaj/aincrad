"""E08556 — Maison-atelier de sculpture de petits oiseaux à queue relevée ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E08556', 'entrance_id': '108556', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+11', 'plan_x': '-808.520000000', 'plan_z': '3139.340000000', 'game_x': '2025.479980469', 'game_y': '0.199999988', 'game_z': '2921.340087891', 'angle_rad': '-2.748719032', 'sx': '0.978333344', 'sy': '1.014853954', 'sz': '1.017241388', 'threshold_x': '2027.473941193', 'threshold_z': '2916.528616333', 'outward_x': '0.382844681', 'outward_z': '-0.923812725', 'shell_width': '16.279466841', 'shell_depth': '10.416551813', 'ground_storey_height': '4.090876290', 'upper_storey_height': '3.156195798', 'storeys': '2', 'door_width': '2.211033357', 'door_height': '2.782729543', 'door_local_x': '0.000000000', 'door_local_z': '5.208275906', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=284
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
