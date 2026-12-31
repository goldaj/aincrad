"""E07537 — Pelotes et fils de laine ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E07537', 'entrance_id': '107537', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+10', 'plan_x': '-1897.170000000', 'plan_z': '2954.350000000', 'game_x': '936.830017090', 'game_y': '0.424599975', 'game_z': '2736.350097656', 'angle_rad': '-2.526713146', 'sx': '1.031666675', 'sy': '1.070878267', 'sz': '1.150000011', 'threshold_x': '940.226569214', 'threshold_z': '2731.540526123', 'outward_x': '0.576860103', 'outward_z': '-0.816842960', 'shell_width': '17.166933467', 'shell_depth': '11.776000113', 'ground_storey_height': '3.845523858', 'upper_storey_height': '3.330431411', 'storeys': '3', 'door_width': '2.331566685', 'door_height': '2.936348209', 'door_local_x': '0.000000000', 'door_local_z': '5.888000056', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=299
ROLE_INDEX=30
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
