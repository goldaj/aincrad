"""E09117 — Atelier des étuis de petit nécessaire de couture ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E09117', 'entrance_id': '109117', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+11', 'plan_x': '-835.010000000', 'plan_z': '3224.740000000', 'game_x': '1998.989990234', 'game_y': '0.093039997', 'game_z': '3006.739990234', 'angle_rad': '0.407359842', 'sx': '0.957222196', 'sy': '1.081755400', 'sz': '1.223275908', 'threshold_x': '1996.508605194', 'threshold_z': '3012.490647583', 'outward_x': '-0.396186598', 'outward_z': '0.918170017', 'shell_width': '15.928177343', 'shell_depth': '12.526345303', 'ground_storey_height': '4.142041425', 'upper_storey_height': '3.364259293', 'storeys': '2', 'door_width': '2.163322163', 'door_height': '2.966173306', 'door_local_x': '0.000000000', 'door_local_z': '6.263172651', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=349
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
