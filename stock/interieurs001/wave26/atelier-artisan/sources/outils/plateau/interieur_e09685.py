"""E09685 — Maison-atelier de montage des petites girouettes de table ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E09685', 'entrance_id': '109685', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+19_+12', 'plan_x': '2221.920000000', 'plan_z': '3305.640000000', 'game_x': '5055.919921875', 'game_y': '-0.010000000', 'game_z': '3087.639892578', 'angle_rad': '-0.508763502', 'sx': '1.239444419', 'sy': '1.083693266', 'sz': '0.840517251', 'threshold_x': '5058.016121674', 'threshold_z': '3091.398298340', 'outward_x': '0.487097727', 'outward_z': '0.873347471', 'shell_width': '20.624355139', 'shell_depth': '8.606896645', 'ground_storey_height': '4.149461515', 'upper_storey_height': '3.370286057', 'storeys': '2', 'door_width': '2.801144388', 'door_height': '2.971486935', 'door_local_x': '0.000000000', 'door_local_z': '4.303448323', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=368
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
