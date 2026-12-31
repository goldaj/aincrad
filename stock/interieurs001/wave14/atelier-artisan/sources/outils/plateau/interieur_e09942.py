"""E09942 — Atelier des range-livres avec façade basse ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E09942', 'entrance_id': '109942', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+12', 'plan_x': '1201.710000000', 'plan_z': '3345.890000000', 'game_x': '4035.709960938', 'game_y': '-0.059999999', 'game_z': '3127.889892578', 'angle_rad': '0.350113043', 'sx': '0.864444437', 'sy': '1.030187368', 'sz': '1.005172431', 'threshold_x': '4033.944696808', 'threshold_z': '3132.724158630', 'outward_x': '-0.343003995', 'outward_z': '0.939333945', 'shell_width': '14.384355435', 'shell_depth': '10.292965697', 'ground_storey_height': '3.944587434', 'upper_storey_height': '3.203882716', 'storeys': '2', 'door_width': '1.953644428', 'door_height': '2.824773764', 'door_local_x': '0.000000000', 'door_local_z': '5.146482849', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=367
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
