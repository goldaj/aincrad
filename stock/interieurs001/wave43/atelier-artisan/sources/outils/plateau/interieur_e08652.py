"""E08652 — Maison-atelier de montage des broches à petit motif étoilé ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E08652', 'entrance_id': '108652', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+11', 'plan_x': '-2259.620000000', 'plan_z': '3154.580000000', 'game_x': '574.380004883', 'game_y': '0.179999992', 'game_z': '2936.580078125', 'angle_rad': '0.332659734', 'sx': '1.285555606', 'sy': '1.091201663', 'sz': '1.148275838', 'threshold_x': '572.460113373', 'threshold_z': '2942.136937256', 'outward_x': '-0.326558100', 'outward_z': '0.945177130', 'shell_width': '21.391645278', 'shell_depth': '11.758344579', 'ground_storey_height': '4.077820615', 'upper_storey_height': '3.393637172', 'storeys': '3', 'door_width': '2.905355669', 'door_height': '2.992074960', 'door_local_x': '0.000000000', 'door_local_z': '5.879172290', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=283
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
