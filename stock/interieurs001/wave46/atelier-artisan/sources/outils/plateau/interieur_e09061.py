"""E09061 — Maison-atelier de montage des petites maquettes d’arche à garde-corps ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E09061', 'entrance_id': '109061', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+11', 'plan_x': '-660.010000000', 'plan_z': '3216.640000000', 'game_x': '2173.989990234', 'game_y': '0.099999994', 'game_z': '2998.639892578', 'angle_rad': '-2.831971227', 'sx': '0.831111102', 'sy': '0.949421465', 'sz': '1.171551753', 'threshold_x': '2175.817674255', 'threshold_z': '2992.926774902', 'outward_x': '0.304698087', 'outward_z': '-0.952448989', 'shell_width': '13.829688745', 'shell_depth': '11.996689953', 'ground_storey_height': '3.409372482', 'upper_storey_height': '2.952700757', 'storeys': '3', 'door_width': '1.878311092', 'door_height': '2.603313658', 'door_local_x': '0.000000000', 'door_local_z': '5.998344977', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=315
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
