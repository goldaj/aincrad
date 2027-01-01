"""E09091 — Maison-atelier de montage des petits porte-linges en X ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E09091', 'entrance_id': '109091', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+11', 'plan_x': '1437.920000000', 'plan_z': '3221.880000000', 'game_x': '4271.919921875', 'game_y': '0.099999994', 'game_z': '3003.879882812', 'angle_rad': '2.868797687', 'sx': '0.871111109', 'sy': '0.995826006', 'sz': '0.856034502', 'threshold_x': '4270.739063950', 'threshold_z': '2999.659058533', 'outward_x': '-0.269424099', 'outward_z': '-0.963021627', 'shell_width': '14.495288848', 'shell_depth': '8.765793299', 'ground_storey_height': '3.813017777', 'upper_storey_height': '3.097018878', 'storeys': '2', 'door_width': '1.968711106', 'door_height': '2.730554908', 'door_local_x': '0.000000000', 'door_local_z': '4.382896650', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=367
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
