"""E06587 — Maison-atelier de bourses à couture à trois petites brides ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E06587', 'entrance_id': '106587', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+10', 'plan_x': '1359.910000000', 'plan_z': '2792.160000000', 'game_x': '4193.910156250', 'game_y': '0.629999995', 'game_z': '2574.159912109', 'angle_rad': '3.049788334', 'sx': '0.953888898', 'sy': '0.978458941', 'sz': '0.994827592', 'threshold_x': '4193.443205910', 'threshold_z': '2569.087843933', 'outward_x': '-0.091675419', 'outward_z': '-0.995788942', 'shell_width': '15.872711265', 'shell_depth': '10.187034545', 'ground_storey_height': '3.513646057', 'upper_storey_height': '3.043007306', 'storeys': '3', 'door_width': '2.155788910', 'door_height': '2.682934416', 'door_local_x': '0.000000000', 'door_local_z': '5.093517272', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=187
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
