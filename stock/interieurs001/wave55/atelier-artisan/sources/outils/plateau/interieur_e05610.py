"""E05610 — Maison-atelier de tournage de petites colonnes à deux chapiteaux ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E05610', 'entrance_id': '105610', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+09', 'plan_x': '-1678.790000000', 'plan_z': '2630.730000000', 'game_x': '1155.209960938', 'game_y': '0.829999983', 'game_z': '2412.729980469', 'angle_rad': '0.668461120', 'sx': '0.782777779', 'sy': '1.099686146', 'sz': '1.087931046', 'threshold_x': '1151.757663574', 'threshold_z': '2417.101347351', 'outward_x': '-0.619779045', 'outward_z': '0.784776360', 'shell_width': '13.025422243', 'shell_depth': '11.140413907', 'ground_storey_height': '4.109527127', 'upper_storey_height': '3.420023913', 'storeys': '3', 'door_width': '1.769077781', 'door_height': '3.015339412', 'door_local_x': '0.000000000', 'door_local_z': '5.570206953', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=103
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
