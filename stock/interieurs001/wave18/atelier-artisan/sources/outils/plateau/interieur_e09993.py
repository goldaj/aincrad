"""E09993 — Atelier des plateaux de repas à petits pieds ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E09993', 'entrance_id': '109993', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+12', 'plan_x': '1849.110000000', 'plan_z': '3353.440000000', 'game_x': '4683.109863281', 'game_y': '-0.061759997', 'game_z': '3135.439941406', 'angle_rad': '0.408232517', 'sx': '1.307777800', 'sy': '0.960896194', 'sz': '0.905172418', 'threshold_x': '4681.270030670', 'threshold_z': '3139.693580627', 'outward_x': '-0.396987711', 'outward_z': '0.917823925', 'shell_width': '21.761422588', 'shell_depth': '9.268965565', 'ground_storey_height': '3.873372558', 'upper_storey_height': '2.988387163', 'storeys': '2', 'door_width': '2.955577827', 'door_height': '2.634777364', 'door_local_x': '0.000000000', 'door_local_z': '4.634482782', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=321
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
