"""E06964 — Maison-atelier de montage des cadres pour petits relevés ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E06964', 'entrance_id': '106964', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+19_+10', 'plan_x': '2073.360000000', 'plan_z': '2856.010000000', 'game_x': '4907.359863281', 'game_y': '0.550000012', 'game_z': '2638.010009766', 'angle_rad': '-2.906147717', 'sx': '1.129444411', 'sy': '1.015212655', 'sz': '1.125862040', 'threshold_x': '4908.704560699', 'threshold_z': '2632.404632568', 'outward_x': '0.233275670', 'outward_z': '-0.972410645', 'shell_width': '18.793954997', 'shell_depth': '11.528827290', 'ground_storey_height': '3.887249256', 'upper_storey_height': '3.157311357', 'storeys': '2', 'door_width': '2.552544369', 'door_height': '2.783713100', 'door_local_x': '0.000000000', 'door_local_z': '5.764413645', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=231
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
