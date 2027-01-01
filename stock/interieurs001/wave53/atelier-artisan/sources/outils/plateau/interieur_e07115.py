"""E07115 — Maison-atelier de cahiers à dos arrondi et trois nerfs ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E07115', 'entrance_id': '107115', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+06_+10', 'plan_x': '-1059.610000000', 'plan_z': '2882.590000000', 'game_x': '1774.390014648', 'game_y': '0.519999981', 'game_z': '2664.590087891', 'angle_rad': '2.800031732', 'sx': '0.858333342', 'sy': '0.964793980', 'sz': '1.065517262', 'threshold_x': '1772.562667236', 'threshold_z': '2659.449784546', 'outward_x': '-0.334958251', 'outward_z': '-0.942232970', 'shell_width': '14.282666805', 'shell_depth': '10.910896762', 'ground_storey_height': '3.694196150', 'upper_storey_height': '3.000509278', 'storeys': '2', 'door_width': '1.939833352', 'door_height': '2.645465093', 'door_local_x': '0.000000000', 'door_local_z': '5.455448381', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=166
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
