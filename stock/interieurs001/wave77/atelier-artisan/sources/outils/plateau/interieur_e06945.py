"""E06945 — Maison-atelier de chandeliers à feuille latérale et coupelle évasée ; invention non canonique, recette métier v77."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v77 import construire_candidat,run
ROW={'origin': 'E06945', 'entrance_id': '106945', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+10', 'plan_x': '-1583.330000000', 'plan_z': '2852.330000000', 'game_x': '1250.670043945', 'game_y': '0.560000002', 'game_z': '2634.330078125', 'angle_rad': '0.319569790', 'sx': '1.253333306', 'sy': '0.981851995', 'sz': '0.826724144', 'threshold_x': '1249.340266571', 'threshold_z': '2638.348600464', 'outward_x': '-0.314158161', 'outward_z': '0.949370660', 'shell_width': '20.855466207', 'shell_depth': '8.465655238', 'ground_storey_height': '3.525830514', 'upper_storey_height': '3.053559704', 'storeys': '3', 'door_width': '2.832533271', 'door_height': '2.692238170', 'door_local_x': '0.000000000', 'door_local_z': '4.232827619', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=113
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
