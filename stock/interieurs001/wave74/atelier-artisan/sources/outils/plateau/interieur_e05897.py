"""E05897 — Maison-atelier de pots à deux épaules et deux filets étagés ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E05897', 'entrance_id': '105897', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+09', 'plan_x': '-1896.060000000', 'plan_z': '2678.430000000', 'game_x': '937.940002441', 'game_y': '0.769999981', 'game_z': '2460.429931641', 'angle_rad': '2.975437304', 'sx': '1.178888830', 'sy': '1.095312715', 'sz': '0.985344817', 'threshold_x': '937.105606155', 'threshold_z': '2455.454445801', 'outward_x': '-0.165391880', 'outward_z': '-0.986227928', 'shell_width': '19.616710136', 'shell_depth': '10.089930922', 'ground_storey_height': '3.933267958', 'upper_storey_height': '3.406422542', 'storeys': '3', 'door_width': '2.664288756', 'door_height': '3.003347463', 'door_local_x': '0.000000000', 'door_local_z': '5.044965461', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=143
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
