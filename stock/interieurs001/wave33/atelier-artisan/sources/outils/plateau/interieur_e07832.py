"""E07832 — Maison-atelier de montage des supports de plantes à trois montants ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E07832', 'entrance_id': '107832', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+10', 'plan_x': '-1200.350000000', 'plan_z': '3011.190000000', 'game_x': '1633.650024414', 'game_y': '0.359999985', 'game_z': '2793.189941406', 'angle_rad': '3.049613796', 'sx': '1.367777752', 'sy': '1.016792774', 'sz': '1.018965574', 'threshold_x': '1633.170837555', 'threshold_z': '2787.994890747', 'outward_x': '-0.091849221', 'outward_z': '-0.995772926', 'shell_width': '22.759821795', 'shell_depth': '10.434207473', 'ground_storey_height': '4.098691673', 'upper_storey_height': '3.162225528', 'storeys': '2', 'door_width': '3.091177720', 'door_height': '2.788045787', 'door_local_x': '0.000000000', 'door_local_z': '5.217103737', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=237
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
