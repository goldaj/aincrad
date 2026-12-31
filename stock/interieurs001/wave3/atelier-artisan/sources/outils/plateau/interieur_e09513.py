"""E09513 — Balais et brosses du foyer ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E09513', 'entrance_id': '109513', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+11', 'plan_x': '1841.430000000', 'plan_z': '3280.710000000', 'game_x': '4675.430175781', 'game_y': '0.020000000', 'game_z': '3062.709960938', 'angle_rad': '-2.637716099', 'sx': '1.414999950', 'sy': '0.985575795', 'sz': '1.152586168', 'threshold_x': '4678.279436340', 'threshold_z': '3057.542141113', 'outward_x': '0.482823925', 'outward_z': '-0.875717453', 'shell_width': '23.545599176', 'shell_depth': '11.802482361', 'ground_storey_height': '3.539202680', 'upper_storey_height': '3.065140723', 'storeys': '3', 'door_width': '3.197899888', 'door_height': '2.702448830', 'door_local_x': '0.000000000', 'door_local_z': '5.901241180', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=326
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
