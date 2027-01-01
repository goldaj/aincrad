"""E07075 — Maison-atelier de bobines couchées à ruban noué ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E07075', 'entrance_id': '107075', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+06_+10', 'plan_x': '-1279.840000000', 'plan_z': '2876.120000000', 'game_x': '1554.160034180', 'game_y': '0.519999981', 'game_z': '2658.120117188', 'angle_rad': '2.796890123', 'sx': '0.946111121', 'sy': '1.056722760', 'sz': '0.954310330', 'threshold_x': '1552.508949738', 'threshold_z': '2653.521466370', 'outward_x': '-0.337916721', 'outward_z': '-0.941176014', 'shell_width': '15.743289052', 'shell_depth': '9.772137776', 'ground_storey_height': '4.046191449', 'upper_storey_height': '3.286407784', 'storeys': '2', 'door_width': '2.138211133', 'door_height': '2.897533808', 'door_local_x': '0.000000000', 'door_local_z': '4.886068888', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=212
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
