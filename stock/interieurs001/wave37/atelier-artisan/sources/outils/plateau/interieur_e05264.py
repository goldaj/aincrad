"""E05264 — Maison-atelier de montage des petits tirants à anneau et traverse ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E05264', 'entrance_id': '105264', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+09', 'plan_x': '774.740000000', 'plan_z': '2575.550000000', 'game_x': '3608.739990234', 'game_y': '0.899800003', 'game_z': '2357.550048828', 'angle_rad': '-0.548382445', 'sx': '1.172777770', 'sy': '1.027676225', 'sz': '1.262931041', 'threshold_x': '3612.110872803', 'threshold_z': '2363.068108521', 'outward_x': '0.521307541', 'outward_z': '0.853368882', 'shell_width': '19.515022088', 'shell_depth': '12.932413860', 'ground_storey_height': '3.934972264', 'upper_storey_height': '3.196073059', 'storeys': '2', 'door_width': '2.650477760', 'door_height': '2.817888208', 'door_local_x': '0.000000000', 'door_local_z': '6.466206930', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=59
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
