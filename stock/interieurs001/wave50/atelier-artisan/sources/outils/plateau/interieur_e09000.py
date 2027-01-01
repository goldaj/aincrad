"""E09000 — Maison-atelier de montage des broches à trois perles en arc ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E09000', 'entrance_id': '109000', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+11', 'plan_x': '-629.500000000', 'plan_z': '3207.980000000', 'game_x': '2204.500000000', 'game_y': '0.109999999', 'game_z': '2989.979980469', 'angle_rad': '0.317824477', 'sx': '0.921666649', 'sy': '1.021905899', 'sz': '0.896551712', 'threshold_x': '2203.065513916', 'threshold_z': '2994.340429382', 'outward_x': '-0.312500735', 'outward_z': '0.949917518', 'shell_width': '15.336533032', 'shell_depth': '9.180689528', 'ground_storey_height': '3.818862345', 'upper_storey_height': '3.178127346', 'storeys': '3', 'door_width': '2.082966626', 'door_height': '2.802065975', 'door_local_x': '0.000000000', 'door_local_z': '4.590344764', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=340
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
