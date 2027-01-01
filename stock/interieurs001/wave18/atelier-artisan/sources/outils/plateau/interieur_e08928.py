"""E08928 — Atelier des médaillons à motifs de gouttes ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E08928', 'entrance_id': '108928', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+16_+11', 'plan_x': '1320.110000000', 'plan_z': '3197.310000000', 'game_x': '4154.109863281', 'game_y': '0.122759998', 'game_z': '2979.310058594', 'angle_rad': '2.947686580', 'sx': '1.261111129', 'sy': '1.023573995', 'sz': '0.939655144', 'threshold_x': '4153.182809525', 'threshold_z': '2974.589187622', 'outward_x': '-0.192693225', 'outward_z': '-0.981259049', 'shell_width': '20.984889178', 'shell_depth': '9.622068676', 'ground_storey_height': '4.126026772', 'upper_storey_height': '3.183315123', 'storeys': '2', 'door_width': '2.850111150', 'door_height': '2.806639893', 'door_local_x': '0.000000000', 'door_local_z': '4.811034338', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=279
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
