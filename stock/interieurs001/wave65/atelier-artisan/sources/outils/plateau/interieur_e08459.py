"""E08459 — Maison-atelier de petits gâteaux à trois noix et filet de sucre ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E08459', 'entrance_id': '108459', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+11', 'plan_x': '-1708.650000000', 'plan_z': '3124.810000000', 'game_x': '1125.349975586', 'game_y': '0.212760001', 'game_z': '2906.810058594', 'angle_rad': '0.640012221', 'sx': '0.976111106', 'sy': '1.061338902', 'sz': '1.162068978', 'threshold_x': '1121.796727905', 'threshold_z': '2911.582319031', 'outward_x': '-0.597205244', 'outward_z': '0.802088460', 'shell_width': '16.242488808', 'shell_depth': '11.899586339', 'ground_storey_height': '3.966223475', 'upper_storey_height': '3.300763984', 'storeys': '3', 'door_width': '2.206011100', 'door_height': '2.910191268', 'door_local_x': '0.000000000', 'door_local_z': '5.949793169', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=229
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
