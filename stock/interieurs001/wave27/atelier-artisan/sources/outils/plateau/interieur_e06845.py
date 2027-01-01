"""E06845 — Maison-atelier de montage des étuis de voyage en tissu roulé ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E06845', 'entrance_id': '106845', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+10', 'plan_x': '-654.650000000', 'plan_z': '2835.110000000', 'game_x': '2179.350097656', 'game_y': '0.571559966', 'game_z': '2617.110107422', 'angle_rad': '0.357792503', 'sx': '1.102777723', 'sy': '1.038291931', 'sz': '0.868103442', 'threshold_x': '2177.793534546', 'threshold_z': '2621.273324585', 'outward_x': '-0.350207387', 'outward_z': '0.936672187', 'shell_width': '18.350221319', 'shell_depth': '8.889379250', 'ground_storey_height': '4.185354774', 'upper_storey_height': '3.229087906', 'storeys': '2', 'door_width': '2.492277655', 'door_height': '2.846996475', 'door_local_x': '0.000000000', 'door_local_z': '4.444689625', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=176
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
