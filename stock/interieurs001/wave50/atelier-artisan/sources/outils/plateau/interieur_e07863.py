"""E07863 — Maison-atelier de fabrication des petits treillages décoratifs à triangles croisés ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E07863', 'entrance_id': '107863', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+10', 'plan_x': '667.100000000', 'plan_z': '3017.350000000', 'game_x': '3501.100097656', 'game_y': '0.349999994', 'game_z': '2799.350097656', 'angle_rad': '-0.214850031', 'sx': '1.196111106', 'sy': '1.068056226', 'sz': '0.893103456', 'threshold_x': '3502.074999237', 'threshold_z': '2803.817653809', 'outward_x': '0.213200910', 'outward_z': '0.977008379', 'shell_width': '19.903288809', 'shell_depth': '9.145379394', 'ground_storey_height': '3.835389907', 'upper_storey_height': '3.321654862', 'storeys': '3', 'door_width': '2.703211100', 'door_height': '2.928610171', 'door_local_x': '0.000000000', 'door_local_z': '4.572689697', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=193
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
