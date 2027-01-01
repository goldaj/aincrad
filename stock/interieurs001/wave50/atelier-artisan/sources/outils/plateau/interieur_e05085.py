"""E05085 — Maison-atelier de montage de petits bancs à deux traverses courbes ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E05085', 'entrance_id': '105085', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+11_+09', 'plan_x': '137.070000000', 'plan_z': '2547.130000000', 'game_x': '2971.070068359', 'game_y': '0.930000007', 'game_z': '2329.129882812', 'angle_rad': '-2.873510077', 'sx': '0.706666652', 'sy': '1.139991999', 'sz': '0.968103469', 'threshold_x': '2972.383011169', 'threshold_z': '2324.350243225', 'outward_x': '0.264882991', 'outward_z': '-0.964280561', 'shell_width': '11.758933086', 'shell_depth': '9.913379526', 'ground_storey_height': '4.093711267', 'upper_storey_height': '3.545375116', 'storeys': '3', 'door_width': '1.597066633', 'door_height': '3.125858060', 'door_local_x': '0.000000000', 'door_local_z': '4.956689763', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=41
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
