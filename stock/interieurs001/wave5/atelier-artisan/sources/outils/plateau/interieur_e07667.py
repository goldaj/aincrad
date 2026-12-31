"""E07667 — Planchettes à découper ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E07667', 'entrance_id': '107667', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+10', 'plan_x': '2525.040000000', 'plan_z': '2978.670000000', 'game_x': '5359.040039062', 'game_y': '0.399999976', 'game_z': '2760.669921875', 'angle_rad': '-2.959031202', 'sx': '0.843333308', 'sy': '0.973236024', 'sz': '1.112068954', 'threshold_x': '5360.073741760', 'threshold_z': '2755.070748901', 'outward_x': '0.181549051', 'outward_z': '-0.983381890', 'shell_width': '14.033066240', 'shell_depth': '11.387586093', 'ground_storey_height': '3.923114414', 'upper_storey_height': '3.026764036', 'storeys': '2', 'door_width': '1.905933275', 'door_height': '2.668613179', 'door_local_x': '0.000000000', 'door_local_z': '5.693793046', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=191
ROLE_INDEX=34
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
