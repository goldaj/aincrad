"""E05470 — Maison-atelier de tiroirs à deux séparations courbes ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E05470', 'entrance_id': '105470', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+09', 'plan_x': '-789.740000000', 'plan_z': '2608.920000000', 'game_x': '2044.260009766', 'game_y': '0.859999955', 'game_z': '2390.919921875', 'angle_rad': '0.441219253', 'sx': '0.789999998', 'sy': '1.027907014', 'sz': '1.132758656', 'threshold_x': '2041.783282471', 'threshold_z': '2396.164216309', 'outward_x': '-0.427042270', 'outward_z': '0.904231663', 'shell_width': '13.145599960', 'shell_depth': '11.599448642', 'ground_storey_height': '3.935855956', 'upper_storey_height': '3.196790813', 'storeys': '2', 'door_width': '1.785399995', 'door_height': '2.818521032', 'door_local_x': '0.000000000', 'door_local_z': '5.799724321', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=49
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
