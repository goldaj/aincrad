"""E09016 — Maison-atelier de pots à deux frondes ramifiées et feuilles alternées ; invention non canonique, recette métier v77."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v77 import construire_candidat,run
ROW={'origin': 'E09016', 'entrance_id': '109016', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+11', 'plan_x': '-2053.350000000', 'plan_z': '3210.560000000', 'game_x': '780.650024414', 'game_y': '0.109999999', 'game_z': '2992.560058594', 'angle_rad': '-0.511556010', 'sx': '1.127777755', 'sy': '1.151520729', 'sz': '0.932758607', 'threshold_x': '782.987906799', 'threshold_z': '2996.724412842', 'outward_x': '0.489534654', 'outward_z': '0.871983843', 'shell_width': '18.766221846', 'shell_depth': '9.551448131', 'ground_storey_height': '4.135110938', 'upper_storey_height': '3.581229467', 'storeys': '3', 'door_width': '2.548777727', 'door_height': '3.157469839', 'door_local_x': '0.000000000', 'door_local_z': '4.775724066', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=268
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
