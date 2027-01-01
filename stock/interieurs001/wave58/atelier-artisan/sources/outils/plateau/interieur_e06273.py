"""E06273 — Maison-atelier de bols à lèvre à double courbe ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E06273', 'entrance_id': '106273', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+09', 'plan_x': '1123.330000000', 'plan_z': '2740.630000000', 'game_x': '3957.330078125', 'game_y': '0.689999998', 'game_z': '2522.629882812', 'angle_rad': '3.041934347', 'sx': '1.097777745', 'sy': '1.068128824', 'sz': '1.029310392', 'threshold_x': '3956.805740967', 'threshold_z': '2517.385962524', 'outward_x': '-0.099493424', 'outward_z': '-0.995038220', 'shell_width': '18.267021685', 'shell_depth': '10.540138413', 'ground_storey_height': '4.089865268', 'upper_storey_height': '3.321880643', 'storeys': '2', 'door_width': '2.480977705', 'door_height': '2.928809236', 'door_local_x': '0.000000000', 'door_local_z': '5.270069207', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=153
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
