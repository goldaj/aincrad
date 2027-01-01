"""E09270 — Maison-atelier de montage des petits pendants à cadre asymétrique ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E09270', 'entrance_id': '109270', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+11', 'plan_x': '-1456.560000000', 'plan_z': '3246.910000000', 'game_x': '1377.439941406', 'game_y': '0.059999999', 'game_z': '3028.909912109', 'angle_rad': '2.812249027', 'sx': '0.733888889', 'sy': '1.054835796', 'sz': '0.902586215', 'threshold_x': '1375.945330200', 'threshold_z': '3024.537040100', 'outward_x': '-0.323422002', 'outward_z': '-0.946254833', 'shell_width': '12.211911113', 'shell_depth': '9.242482841', 'ground_storey_height': '4.038966264', 'upper_storey_height': '3.280539327', 'storeys': '2', 'door_width': '1.658588889', 'door_height': '2.892359754', 'door_local_x': '0.000000000', 'door_local_z': '4.621241421', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=341
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
