"""E08576 — Maison-atelier de montage des étuis à bride croisée sous boucle ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E08576', 'entrance_id': '108576', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+11', 'plan_x': '1929.280000000', 'plan_z': '3142.500000000', 'game_x': '4763.279785156', 'game_y': '0.199999988', 'game_z': '2924.500000000', 'angle_rad': '-2.732487492', 'sx': '0.938333333', 'sy': '0.964539587', 'sz': '1.128448298', 'threshold_x': '4765.578069916', 'threshold_z': '2919.199133301', 'outward_x': '0.397788494', 'outward_z': '-0.917477146', 'shell_width': '15.613866662', 'shell_depth': '11.555310571', 'ground_storey_height': '3.463661659', 'upper_storey_height': '2.999718117', 'storeys': '3', 'door_width': '2.120633333', 'door_height': '2.644767549', 'door_local_x': '0.000000000', 'door_local_z': '5.777655286', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=271
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
