"""E05768 — Maison-atelier de fabrication des petits tabourets à pied central ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E05768', 'entrance_id': '105768', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+09', 'plan_x': '-802.070000000', 'plan_z': '2657.530000000', 'game_x': '2031.930053711', 'game_y': '0.791879952', 'game_z': '2439.530029297', 'angle_rad': '-2.694613822', 'sx': '1.178333344', 'sy': '1.026855946', 'sz': '0.838793117', 'threshold_x': '2033.786374054', 'threshold_z': '2435.657324524', 'outward_x': '0.432243151', 'outward_z': '-0.901757095', 'shell_width': '19.607466836', 'shell_depth': '8.589241520', 'ground_storey_height': '3.931831416', 'upper_storey_height': '3.193521991', 'storeys': '2', 'door_width': '2.663033356', 'door_height': '2.815639003', 'door_local_x': '0.000000000', 'door_local_z': '4.294620760', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=67
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
