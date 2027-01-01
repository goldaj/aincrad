"""E08084 — Maison-atelier de petits biscuits à points de noix ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E08084', 'entrance_id': '108084', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+11', 'plan_x': '-1722.940000000', 'plan_z': '3059.900000000', 'game_x': '1111.060058594', 'game_y': '0.299999982', 'game_z': '2841.899902344', 'angle_rad': '0.657116489', 'sx': '1.269999951', 'sy': '1.033650041', 'sz': '0.872413805', 'threshold_x': '1108.331600037', 'threshold_z': '2845.436489258', 'outward_x': '-0.610836355', 'outward_z': '0.791756874', 'shell_width': '21.132799193', 'shell_depth': '8.933517359', 'ground_storey_height': '3.862750202', 'upper_storey_height': '3.214651626', 'storeys': '3', 'door_width': '2.870199890', 'door_height': '2.834268411', 'door_local_x': '0.000000000', 'door_local_z': '4.466758679', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=242
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
