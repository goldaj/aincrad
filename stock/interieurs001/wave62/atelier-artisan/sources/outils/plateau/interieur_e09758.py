"""E09758 — Maison-atelier de maquettes de pontons à toit à deux pans ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E09758', 'entrance_id': '109758', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+12', 'plan_x': '1104.950000000', 'plan_z': '3316.150000000', 'game_x': '3938.949951172', 'game_y': '-0.020000000', 'game_z': '3098.149902344', 'angle_rad': '2.614154183', 'sx': '0.943888907', 'sy': '1.017910480', 'sz': '1.116379310', 'threshold_x': '3936.073034363', 'threshold_z': '3093.210830688', 'outward_x': '-0.503321580', 'outward_z': '-0.864099177', 'shell_width': '15.706311410', 'shell_depth': '11.431724129', 'ground_storey_height': '3.803931466', 'upper_storey_height': '3.165701594', 'storeys': '3', 'door_width': '2.133188929', 'door_height': '2.791110538', 'door_local_x': '0.000000000', 'door_local_z': '5.715862065', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=377
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
