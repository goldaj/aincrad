"""E09876 — Maison-atelier de maquettes de pontons à toit asymétrique ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E09876', 'entrance_id': '109876', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+12', 'plan_x': '-2453.100000000', 'plan_z': '3335.080000000', 'game_x': '380.899993896', 'game_y': '-0.048319999', 'game_z': '3117.080078125', 'angle_rad': '-2.763379796', 'sx': '1.177222181', 'sy': '0.955651641', 'sz': '1.081034531', 'threshold_x': '382.943811035', 'threshold_z': '3111.936354370', 'outward_x': '0.369260222', 'outward_z': '-0.929326040', 'shell_width': '19.588977091', 'shell_depth': '11.069793596', 'ground_storey_height': '3.571270182', 'upper_storey_height': '2.972076603', 'storeys': '3', 'door_width': '2.660522129', 'door_height': '2.620396799', 'door_local_x': '0.000000000', 'door_local_z': '5.534896798', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=398
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
