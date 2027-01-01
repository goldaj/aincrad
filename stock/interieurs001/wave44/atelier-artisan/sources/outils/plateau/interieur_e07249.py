"""E07249 — Maison-atelier de préparation des pots à feuilles retombantes ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E07249', 'entrance_id': '107249', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+10', 'plan_x': '1697.070000000', 'plan_z': '2907.770000000', 'game_x': '4531.069824219', 'game_y': '0.480919987', 'game_z': '2689.770019531', 'angle_rad': '-2.831098587', 'sx': '1.132222213', 'sy': '1.039623260', 'sz': '1.018103475', 'threshold_x': '4532.662452698', 'threshold_z': '2684.806586304', 'outward_x': '0.305529115', 'outward_z': '-0.952182734', 'shell_width': '18.840177617', 'shell_depth': '10.425379586', 'ground_storey_height': '3.733287128', 'upper_storey_height': '3.233228340', 'storeys': '3', 'door_width': '2.558822200', 'door_height': '2.850646980', 'door_local_x': '0.000000000', 'door_local_z': '5.212689793', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=247
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
