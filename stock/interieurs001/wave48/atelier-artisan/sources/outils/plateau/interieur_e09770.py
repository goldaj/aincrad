"""E09770 — Maison-atelier de montage des plateaux de repas avec assiette et pot à lait ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E09770', 'entrance_id': '109770', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+12', 'plan_x': '-1007.300000000', 'plan_z': '3318.240000000', 'game_x': '1826.699951172', 'game_y': '-0.020000000', 'game_z': '3100.239990234', 'angle_rad': '2.751511579', 'sx': '0.818888878', 'sy': '1.051294088', 'sz': '1.122413779', 'threshold_x': '1824.514669189', 'threshold_z': '3094.924938354', 'outward_x': '-0.380263401', 'outward_z': '-0.924878233', 'shell_width': '13.626310929', 'shell_depth': '11.493517099', 'ground_storey_height': '3.775197071', 'upper_storey_height': '3.269524615', 'storeys': '3', 'door_width': '1.850688864', 'door_height': '2.882648390', 'door_local_x': '0.000000000', 'door_local_z': '5.746758550', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=378
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
