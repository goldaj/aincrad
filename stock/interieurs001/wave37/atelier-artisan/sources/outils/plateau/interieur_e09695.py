"""E09695 — Maison-atelier de montage des petits supports de linge et petite vasque ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E09695', 'entrance_id': '109695', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+12', 'plan_x': '-1657.440000000', 'plan_z': '3306.660000000', 'game_x': '1176.560058594', 'game_y': '-0.010000000', 'game_z': '3088.659912109', 'angle_rad': '-0.271224165', 'sx': '1.241111070', 'sy': '0.947482407', 'sz': '1.071551766', 'threshold_x': '1178.029911041', 'threshold_z': '3093.945696411', 'outward_x': '0.267911052', 'outward_z': '0.963443651', 'shell_width': '20.652088207', 'shell_depth': '10.972690081', 'ground_storey_height': '3.819301583', 'upper_storey_height': '2.946670286', 'storeys': '2', 'door_width': '2.804911018', 'door_height': '2.597996760', 'door_local_x': '0.000000000', 'door_local_z': '5.486345040', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=400
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
