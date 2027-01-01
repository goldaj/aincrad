"""E09609 — Maison-atelier de montage des petites maquettes décoratives de tour ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E09609', 'entrance_id': '109609', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+12', 'plan_x': '1943.570000000', 'plan_z': '3294.470000000', 'game_x': '4777.569824219', 'game_y': '0.004120000', 'game_z': '3076.469970703', 'angle_rad': '-2.650806064', 'sx': '1.136111075', 'sy': '1.134341717', 'sz': '1.225862062', 'threshold_x': '4780.528022156', 'threshold_z': '3070.934409790', 'outward_x': '0.471319777', 'outward_z': '-0.881962396', 'shell_width': '18.904888290', 'shell_depth': '12.552827515', 'ground_storey_height': '4.073421105', 'upper_storey_height': '3.527802739', 'storeys': '3', 'door_width': '2.567611030', 'door_height': '3.110364987', 'door_local_x': '0.000000000', 'door_local_z': '6.276413758', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=292
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
