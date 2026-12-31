"""E05878 — Rouleaux de fils de pêche ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E05878', 'entrance_id': '105878', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+09', 'plan_x': '1162.560000000', 'plan_z': '2676.040000000', 'game_x': '3996.560058594', 'game_y': '0.769999981', 'game_z': '2458.040039062', 'angle_rad': '2.985909276', 'sx': '1.138888867', 'sy': '0.936434388', 'sz': '1.093103427', 'threshold_x': '3995.692262573', 'threshold_z': '2452.511036987', 'outward_x': '-0.155055248', 'outward_z': '-0.987905800', 'shell_width': '18.951110752', 'shell_depth': '11.193379093', 'ground_storey_height': '3.362735888', 'upper_storey_height': '2.912310947', 'storeys': '3', 'door_width': '2.573888840', 'door_height': '2.567703092', 'door_local_x': '0.000000000', 'door_local_z': '5.596689547', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=146
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
