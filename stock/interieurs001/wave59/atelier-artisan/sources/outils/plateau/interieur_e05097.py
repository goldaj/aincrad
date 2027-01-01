"""E05097 — Maison-atelier de coffrets à trois bandes incrustées ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E05097', 'entrance_id': '105097', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+09', 'plan_x': '-2066.260000000', 'plan_z': '2549.440000000', 'game_x': '767.739990234', 'game_y': '0.930000007', 'game_z': '2331.439941406', 'angle_rad': '-2.558827220', 'sx': '1.266111088', 'sy': '1.105986476', 'sz': '1.217241421', 'threshold_x': '771.169830017', 'threshold_z': '2326.236340332', 'outward_x': '0.550335020', 'outward_z': '-0.834943930', 'shell_width': '21.068088507', 'shell_depth': '12.464552150', 'ground_storey_height': '4.133071461', 'upper_storey_height': '3.439617940', 'storeys': '3', 'door_width': '2.861411059', 'door_height': '3.032614917', 'door_local_x': '0.000000000', 'door_local_z': '6.232276075', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=64
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
