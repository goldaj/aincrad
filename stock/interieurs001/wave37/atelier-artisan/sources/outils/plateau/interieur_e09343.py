"""E09343 — Maison-atelier de montage des petites boîtes de cuir à deux sangles hautes ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E09343', 'entrance_id': '109343', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+11', 'plan_x': '-799.060000000', 'plan_z': '3257.570000000', 'game_x': '2034.939941406', 'game_y': '0.049999997', 'game_z': '3039.570068359', 'angle_rad': '-2.774898981', 'sx': '1.246111144', 'sy': '1.077637434', 'sz': '0.968965514', 'threshold_x': '2036.718650208', 'threshold_z': '3034.938789673', 'outward_x': '0.358530882', 'outward_z': '-0.933517866', 'shell_width': '20.735289434', 'shell_depth': '9.922206866', 'ground_storey_height': '4.027131091', 'upper_storey_height': '3.351452420', 'storeys': '3', 'door_width': '2.816211185', 'door_height': '2.954881844', 'door_local_x': '0.000000000', 'door_local_z': '4.961103433', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=284
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
