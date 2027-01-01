"""E05310 — Maison-atelier de montage de casiers de petites étiquettes ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E05310', 'entrance_id': '105310', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+09', 'plan_x': '-1038.810000000', 'plan_z': '2583.930000000', 'game_x': '1795.189941406', 'game_y': '0.886280000', 'game_z': '2365.929931641', 'angle_rad': '2.464928514', 'sx': '1.081666660', 'sy': '0.959747791', 'sz': '1.182758626', 'threshold_x': '1791.397873230', 'threshold_z': '2361.208489685', 'outward_x': '-0.626195657', 'outward_z': '-0.779665954', 'shell_width': '17.998933222', 'shell_depth': '12.111448335', 'ground_storey_height': '3.586577496', 'upper_storey_height': '2.984815631', 'storeys': '3', 'door_width': '2.444566652', 'door_height': '2.631628444', 'door_local_x': '0.000000000', 'door_local_z': '6.055724168', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=94
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
