"""E08438 — Maison-atelier de plateaux avec deux bols à repas ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E08438', 'entrance_id': '108438', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+11', 'plan_x': '-1935.590000000', 'plan_z': '3121.140000000', 'game_x': '898.409973145', 'game_y': '0.219999999', 'game_z': '2903.139892578', 'angle_rad': '2.626022373', 'sx': '1.190555531', 'sy': '1.028008461', 'sz': '0.855172432', 'threshold_x': '896.251245117', 'threshold_z': '2899.330561218', 'outward_x': '-0.493031080', 'outward_z': '-0.870011698', 'shell_width': '19.810844031', 'shell_depth': '8.756965709', 'ground_storey_height': '3.936244397', 'upper_storey_height': '3.197106314', 'storeys': '2', 'door_width': '2.690655499', 'door_height': '2.818799200', 'door_local_x': '0.000000000', 'door_local_z': '4.378482854', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=316
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
