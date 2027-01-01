"""E05767 — Maison-atelier de montage des petits anneaux de tirage sur support rond ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E05767', 'entrance_id': '105767', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+09_+09', 'plan_x': '-509.790000000', 'plan_z': '2657.200000000', 'game_x': '2324.209960938', 'game_y': '0.793199956', 'game_z': '2439.199951172', 'angle_rad': '0.685565334', 'sx': '1.028333312', 'sy': '1.126086473', 'sz': '1.221551726', 'threshold_x': '2320.250268250', 'threshold_z': '2444.041197205', 'outward_x': '-0.633110716', 'outward_z': '0.774061252', 'shell_width': '17.111466306', 'shell_depth': '12.508689673', 'ground_storey_height': '4.043776526', 'upper_storey_height': '3.502128932', 'storeys': '3', 'door_width': '2.324033284', 'door_height': '3.087729110', 'door_local_x': '0.000000000', 'door_local_z': '6.254344836', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=77
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
