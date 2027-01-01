"""E07239 — Maison-atelier de jardinières à trois plantes basses ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E07239', 'entrance_id': '107239', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+10', 'plan_x': '1774.360000000', 'plan_z': '2904.760000000', 'game_x': '4608.359863281', 'game_y': '0.489999980', 'game_z': '2686.760009766', 'angle_rad': '0.302989161', 'sx': '1.190000014', 'sy': '0.989270926', 'sz': '0.986206899', 'threshold_x': '4606.853257141', 'threshold_z': '2691.579384155', 'outward_x': '-0.298374537', 'outward_z': '0.954448865', 'shell_width': '19.801600237', 'shell_depth': '10.098758650', 'ground_storey_height': '3.696905449', 'upper_storey_height': '3.076632578', 'storeys': '3', 'door_width': '2.689400032', 'door_height': '2.712580878', 'door_local_x': '0.000000000', 'door_local_z': '5.049379325', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=226
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
