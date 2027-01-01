"""E09154 — Atelier des housses de carnet à rabat rond ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E09154', 'entrance_id': '109154', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+19_+11', 'plan_x': '2169.320000000', 'plan_z': '3230.180000000', 'game_x': '5003.319824219', 'game_y': '0.089999996', 'game_z': '3012.179931641', 'angle_rad': '-0.509810694', 'sx': '1.036666689', 'sy': '1.032248855', 'sz': '0.938793129', 'threshold_x': '5005.665512848', 'threshold_z': '3016.375327759', 'outward_x': '0.488012022', 'outward_z': '0.872836907', 'shell_width': '17.250133700', 'shell_depth': '9.613241645', 'ground_storey_height': '3.952480864', 'upper_storey_height': '3.210293938', 'storeys': '2', 'door_width': '2.342866716', 'door_height': '2.830426359', 'door_local_x': '0.000000000', 'door_local_z': '4.806620823', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=289
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
