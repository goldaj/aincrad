"""E07384 — Maison-atelier de préparation des pots à feuilles étroites ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E07384', 'entrance_id': '107384', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+10', 'plan_x': '2348.880000000', 'plan_z': '2930.560000000', 'game_x': '5182.879882812', 'game_y': '0.459999979', 'game_z': '2712.560058594', 'angle_rad': '0.195476869', 'sx': '1.400555535', 'sy': '0.989422619', 'sz': '0.849137910', 'threshold_x': '5182.035432205', 'threshold_z': '2716.824845581', 'outward_x': '-0.194234344', 'outward_z': '0.980955157', 'shell_width': '23.305244106', 'shell_depth': '8.695172195', 'ground_storey_height': '3.988362579', 'upper_storey_height': '3.077104346', 'storeys': '2', 'door_width': '3.165255510', 'door_height': '2.712996822', 'door_local_x': '0.000000000', 'door_local_z': '4.347586098', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=188
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
