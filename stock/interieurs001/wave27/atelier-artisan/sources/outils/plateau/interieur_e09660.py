"""E09660 — Maison-atelier de montage des supports de brosse à poignée ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E09660', 'entrance_id': '109660', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+12', 'plan_x': '-1456.040000000', 'plan_z': '3301.400000000', 'game_x': '1377.959960938', 'game_y': '0.000000000', 'game_z': '3083.399902344', 'angle_rad': '-0.269827908', 'sx': '1.150555546', 'sy': '0.959533751', 'sz': '1.129310363', 'threshold_x': '1379.501261444', 'threshold_z': '3088.972757568', 'outward_x': '0.266565575', 'outward_z': '0.963816784', 'shell_width': '19.145244282', 'shell_depth': '11.564138119', 'ground_storey_height': '3.585777628', 'upper_storey_height': '2.984149966', 'storeys': '3', 'door_width': '2.600255534', 'door_height': '2.631041545', 'door_local_x': '0.000000000', 'door_local_z': '5.782069059', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=365
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
