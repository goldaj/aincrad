"""E09075 — Maison-atelier de montage des petites maquettes de puits à balancier ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E09075', 'entrance_id': '109075', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+11', 'plan_x': '-2464.460000000', 'plan_z': '3218.300000000', 'game_x': '369.540008545', 'game_y': '0.099999994', 'game_z': '3000.300048828', 'angle_rad': '-2.790606927', 'sx': '1.346111071', 'sy': '0.988048434', 'sz': '0.858620686', 'threshold_x': '371.051504517', 'threshold_z': '2996.171924744', 'outward_x': '0.343823606', 'outward_z': '-0.939034253', 'shell_width': '22.399288222', 'shell_depth': '8.792275821', 'ground_storey_height': '3.692336999', 'upper_storey_height': '3.072830631', 'storeys': '3', 'door_width': '3.042211021', 'door_height': '2.709228807', 'door_local_x': '0.000000000', 'door_local_z': '4.396137911', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=329
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
