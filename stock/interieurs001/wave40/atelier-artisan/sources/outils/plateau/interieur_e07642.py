"""E07642 — Maison-atelier de préparation des pots à deux grandes feuilles ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E07642', 'entrance_id': '107642', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+10', 'plan_x': '-763.980000000', 'plan_z': '2974.220000000', 'game_x': '2070.020019531', 'game_y': '0.405119985', 'game_z': '2756.219970703', 'angle_rad': '-2.714859672', 'sx': '0.696111108', 'sy': '1.026505470', 'sz': '0.873275861', 'threshold_x': '2071.870633240', 'threshold_z': '2752.149760437', 'outward_x': '0.413898975', 'outward_z': '-0.910322821', 'shell_width': '11.583288830', 'shell_depth': '8.942344817', 'ground_storey_height': '4.137843551', 'upper_storey_height': '3.192432013', 'storeys': '2', 'door_width': '1.573211103', 'door_height': '2.814677999', 'door_local_x': '0.000000000', 'door_local_z': '4.471172409', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=252
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
