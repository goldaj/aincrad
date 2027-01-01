"""E07415 — Maison-atelier de montage des carnets à page mise en biais ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E07415', 'entrance_id': '107415', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+10', 'plan_x': '-2237.760000000', 'plan_z': '2934.710000000', 'game_x': '596.239990234', 'game_y': '0.453159988', 'game_z': '2716.709960938', 'angle_rad': '-0.056548668', 'sx': '1.136666692', 'sy': '1.008478761', 'sz': '0.943103475', 'threshold_x': '596.512900696', 'threshold_z': '2721.530932312', 'outward_x': '0.056518534', 'outward_z': '0.998401550', 'shell_width': '18.914133747', 'shell_depth': '9.657379585', 'ground_storey_height': '3.861465175', 'upper_storey_height': '3.136368946', 'storeys': '2', 'door_width': '2.568866723', 'door_height': '2.765248762', 'door_local_x': '0.000000000', 'door_local_z': '4.828689793', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=175
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
