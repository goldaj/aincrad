"""E06918 — Atelier des supports de bouquets secs ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E06918', 'entrance_id': '106918', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+10', 'plan_x': '-2207.700000000', 'plan_z': '2848.080000000', 'game_x': '626.299987793', 'game_y': '0.560000002', 'game_z': '2630.080078125', 'angle_rad': '-3.130771612', 'sx': '1.145555569', 'sy': '1.052352786', 'sz': '1.002586174', 'threshold_x': '626.355533729', 'threshold_z': '2624.947137451', 'outward_x': '0.010820830', 'outward_z': '-0.999941453', 'shell_width': '19.062044674', 'shell_depth': '10.266482418', 'ground_storey_height': '3.778998855', 'upper_storey_height': '3.272817165', 'storeys': '3', 'door_width': '2.588955587', 'door_height': '2.885551339', 'door_local_x': '0.000000000', 'door_local_z': '5.133241209', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=207
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
