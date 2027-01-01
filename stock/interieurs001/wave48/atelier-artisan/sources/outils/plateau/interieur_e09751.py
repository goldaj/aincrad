"""E09751 — Maison-atelier de montage des petits porte-linges en échelle à côté évasé ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E09751', 'entrance_id': '109751', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+12', 'plan_x': '-1507.890000000', 'plan_z': '3315.410000000', 'game_x': '1326.109985352', 'game_y': '-0.019639999', 'game_z': '3097.409912109', 'angle_rad': '-0.342608145', 'sx': '0.874999981', 'sy': '1.111629605', 'sz': '1.206896597', 'threshold_x': '1328.185892487', 'threshold_z': '3103.230091553', 'outward_x': '0.335944796', 'outward_z': '0.941881677', 'shell_width': '14.559999681', 'shell_depth': '12.358621151', 'ground_storey_height': '4.154159835', 'upper_storey_height': '3.457168072', 'storeys': '3', 'door_width': '1.977499957', 'door_height': '3.048088378', 'door_local_x': '0.000000000', 'door_local_z': '6.179310575', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=348
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
