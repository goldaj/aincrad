"""E07913 — Maison-atelier de fabrication des petits treillages à diagonale ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E07913', 'entrance_id': '107913', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+10', 'plan_x': '1150.740000000', 'plan_z': '3025.590000000', 'game_x': '3984.739990234', 'game_y': '0.339639992', 'game_z': '2807.590087891', 'angle_rad': '2.956413227', 'sx': '1.336111131', 'sy': '1.115266442', 'sz': '1.076724142', 'threshold_x': '3983.724952393', 'threshold_z': '2802.171511841', 'outward_x': '-0.184122895', 'outward_z': '-0.982903230', 'shell_width': '22.232889219', 'shell_depth': '11.025655215', 'ground_storey_height': '4.004921794', 'upper_storey_height': '3.468478636', 'storeys': '3', 'door_width': '3.019611156', 'door_height': '3.058060585', 'door_local_x': '0.000000000', 'door_local_z': '5.512827607', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=243
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
