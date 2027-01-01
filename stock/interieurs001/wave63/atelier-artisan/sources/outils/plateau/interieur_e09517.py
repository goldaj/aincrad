"""E09517 — Maison-atelier de porte-linges à trois traverses décalées ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E09517', 'entrance_id': '109517', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+04_+11', 'plan_x': '-1668.120000000', 'plan_z': '3280.990000000', 'game_x': '1165.880004883', 'game_y': '0.020000000', 'game_z': '3062.989990234', 'angle_rad': '0.186226635', 'sx': '1.429999983', 'sy': '1.008053899', 'sz': '1.246551744', 'threshold_x': '1164.698300400', 'threshold_z': '3069.261983643', 'outward_x': '-0.185152098', 'outward_z': '0.982709876', 'shell_width': '23.795199724', 'shell_depth': '12.764689859', 'ground_storey_height': '3.767097420', 'upper_storey_height': '3.135047625', 'storeys': '3', 'door_width': '3.231799963', 'door_height': '2.764083791', 'door_local_x': '0.000000000', 'door_local_z': '6.382344929', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=308
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
