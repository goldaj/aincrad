"""E07714 — Maison-atelier de présentoirs à carnet à deux pieds évasés ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E07714', 'entrance_id': '107714', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+08_+10', 'plan_x': '-533.230000000', 'plan_z': '2989.160000000', 'game_x': '2300.770019531', 'game_y': '0.379999995', 'game_z': '2771.159912109', 'angle_rad': '-2.803871421', 'sx': '1.258888839', 'sy': '1.118170142', 'sz': '0.840517253', 'threshold_x': '2302.195915070', 'threshold_z': '2767.099556274', 'outward_x': '0.331337909', 'outward_z': '-0.943512157', 'shell_width': '20.947910274', 'shell_depth': '8.606896675', 'ground_storey_height': '4.178601821', 'upper_storey_height': '3.477509142', 'storeys': '3', 'door_width': '2.845088775', 'door_height': '3.066022530', 'door_local_x': '0.000000000', 'door_local_z': '4.303448337', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=205
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
