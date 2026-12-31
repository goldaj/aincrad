"""E07771 — Fuseaux de laine tressée ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E07771', 'entrance_id': '107771', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+10', 'plan_x': '-2316.230000000', 'plan_z': '3001.180000000', 'game_x': '517.770019531', 'game_y': '0.370000005', 'game_z': '2783.179931641', 'angle_rad': '0.039618976', 'sx': '1.382777754', 'sy': '1.010543585', 'sz': '0.942241379', 'threshold_x': '517.578936672', 'threshold_z': '2788.000421753', 'outward_x': '-0.039608612', 'outward_z': '0.999215271', 'shell_width': '23.009421821', 'shell_depth': '9.648551722', 'ground_storey_height': '4.073501190', 'upper_storey_height': '3.142790549', 'storeys': '2', 'door_width': '3.125077723', 'door_height': '2.770910510', 'door_local_x': '0.000000000', 'door_local_z': '4.824275861', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=176
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
