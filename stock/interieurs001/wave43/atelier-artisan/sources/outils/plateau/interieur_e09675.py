"""E09675 — Maison-atelier de montage des plateaux de repas avec deux gobelets ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E09675', 'entrance_id': '109675', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+12', 'plan_x': '1051.080000000', 'plan_z': '3304.340000000', 'game_x': '3885.080078125', 'game_y': '-0.005360000', 'game_z': '3086.340087891', 'angle_rad': '-0.555363764', 'sx': '0.722777798', 'sy': '1.101765513', 'sz': '0.883620664', 'threshold_x': '3887.465440826', 'threshold_z': '3090.184287109', 'outward_x': '0.527252429', 'outward_z': '0.849708701', 'shell_width': '12.027022559', 'shell_depth': '9.048275604', 'ground_storey_height': '4.117297724', 'upper_storey_height': '3.426490747', 'storeys': '3', 'door_width': '1.633477823', 'door_height': '3.021041038', 'door_local_x': '0.000000000', 'door_local_z': '4.524137802', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=380
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
