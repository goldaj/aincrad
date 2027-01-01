"""E08161 — Maison-atelier de plateaux avec coupe à deux portions de fromage ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E08161', 'entrance_id': '108161', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+11', 'plan_x': '-2441.480000000', 'plan_z': '3071.760000000', 'game_x': '392.519989014', 'game_y': '0.284960002', 'game_z': '2853.760009766', 'angle_rad': '-2.879269668', 'sx': '0.920555581', 'sy': '1.055284023', 'sz': '1.133620656', 'threshold_x': '394.025145721', 'threshold_z': '2848.154430542', 'outward_x': '0.259324766', 'outward_z': '-0.965790177', 'shell_width': '15.318044864', 'shell_depth': '11.608275522', 'ground_storey_height': '3.943596395', 'upper_storey_height': '3.281933312', 'storeys': '3', 'door_width': '2.080455613', 'door_height': '2.893588792', 'door_local_x': '0.000000000', 'door_local_z': '5.804137761', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=233
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
