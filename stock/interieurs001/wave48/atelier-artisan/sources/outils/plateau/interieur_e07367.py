"""E07367 — Maison-atelier de montage des carnets à trois marques de sceau ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E07367', 'entrance_id': '107367', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+10', 'plan_x': '1261.700000000', 'plan_z': '2927.000000000', 'game_x': '4095.699951172', 'game_y': '0.459999979', 'game_z': '2709.000000000', 'angle_rad': '-0.223053080', 'sx': '0.993888869', 'sy': '1.086598873', 'sz': '1.069827586', 'threshold_x': '4096.911622314', 'threshold_z': '2714.341820679', 'outward_x': '0.221208094', 'outward_z': '0.975226630', 'shell_width': '16.538310772', 'shell_depth': '10.955034481', 'ground_storey_height': '4.160587085', 'upper_storey_height': '3.379322495', 'storeys': '2', 'door_width': '2.246188843', 'door_height': '2.979454110', 'door_local_x': '0.000000000', 'door_local_z': '5.477517241', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=224
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
