"""E07581 — Maison-atelier de pots à deux tiges en arc et feuilles hautes ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E07581', 'entrance_id': '107581', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+09_+10', 'plan_x': '-491.340000000', 'plan_z': '2963.430000000', 'game_x': '2342.659912109', 'game_y': '0.418279976', 'game_z': '2745.429931641', 'angle_rad': '0.335277741', 'sx': '1.437222240', 'sy': '1.083462954', 'sz': '0.862931057', 'threshold_x': '2341.206183014', 'threshold_z': '2749.602128296', 'outward_x': '-0.329031459', 'outward_z': '0.944318960', 'shell_width': '23.915378079', 'shell_depth': '8.836414027', 'ground_storey_height': '3.890715466', 'upper_storey_height': '3.369569786', 'storeys': '3', 'door_width': '3.248122263', 'door_height': '2.970855419', 'door_local_x': '0.000000000', 'door_local_z': '4.418207013', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=191
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
