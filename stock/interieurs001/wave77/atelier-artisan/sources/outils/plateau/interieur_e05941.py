"""E05941 — Maison-atelier de boîtes de rangement à deux compartiments à fond et tringle ; invention non canonique, recette métier v77."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v77 import construire_candidat,run
ROW={'origin': 'E05941', 'entrance_id': '105941', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+09', 'plan_x': '512.950000000', 'plan_z': '2685.490000000', 'game_x': '3346.949951172', 'game_y': '0.760039985', 'game_z': '2467.489990234', 'angle_rad': '-2.391275622', 'sx': '1.088888872', 'sy': '0.935454071', 'sz': '0.970689656', 'threshold_x': '3350.338801575', 'threshold_z': '2463.854621277', 'outward_x': '0.681870694', 'outward_z': '-0.731472731', 'shell_width': '18.119110822', 'shell_depth': '9.939862074', 'ground_storey_height': '3.359215567', 'upper_storey_height': '2.909262159', 'storeys': '3', 'door_width': '2.460888850', 'door_height': '2.565015061', 'door_local_x': '0.000000000', 'door_local_z': '4.969931037', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=35
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
