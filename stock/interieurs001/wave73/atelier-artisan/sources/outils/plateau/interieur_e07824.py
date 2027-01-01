"""E07824 — Maison-atelier de jardinières à casiers en trois bandes obliques ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E07824', 'entrance_id': '107824', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+10', 'plan_x': '1261.700000000', 'plan_z': '3008.950000000', 'game_x': '4095.699951172', 'game_y': '0.359999985', 'game_z': '2790.949951172', 'angle_rad': '-0.168075213', 'sx': '1.044444448', 'sy': '1.082059264', 'sz': '0.871551734', 'threshold_x': '4096.446434479', 'threshold_z': '2795.349415283', 'outward_x': '0.167284996', 'outward_z': '0.985908581', 'shell_width': '17.379555614', 'shell_depth': '8.924689752', 'ground_storey_height': '3.885674818', 'upper_storey_height': '3.365204312', 'storeys': '3', 'door_width': '2.360444452', 'door_height': '2.967006502', 'door_local_x': '0.000000000', 'door_local_z': '4.462344876', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=229
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
