"""E06056 — Maison-atelier de poignées tournées à deux collerettes étroites ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E06056', 'entrance_id': '106056', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+09', 'plan_x': '-2216.730000000', 'plan_z': '2704.000000000', 'game_x': '617.270019531', 'game_y': '0.736000001', 'game_z': '2486.000000000', 'angle_rad': '0.288677450', 'sx': '1.350000019', 'sy': '1.012499571', 'sz': '1.168965469', 'threshold_x': '615.566152344', 'threshold_z': '2491.737446899', 'outward_x': '-0.284684650', 'outward_z': '0.958621224', 'shell_width': '22.464000315', 'shell_depth': '11.970206400', 'ground_storey_height': '3.783710896', 'upper_storey_height': '3.148873665', 'storeys': '3', 'door_width': '3.051000043', 'door_height': '2.776273823', 'door_local_x': '0.000000000', 'door_local_z': '5.985103200', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=64
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
