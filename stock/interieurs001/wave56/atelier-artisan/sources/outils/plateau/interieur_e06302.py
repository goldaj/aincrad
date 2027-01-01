"""E06302 — Maison-atelier de cadres à tissage à deux éventails ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E06302', 'entrance_id': '106302', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+12_+09', 'plan_x': '384.930000000', 'plan_z': '2744.920000000', 'game_x': '3218.929931641', 'game_y': '0.682319999', 'game_z': '2526.919921875', 'angle_rad': '-2.477843912', 'sx': '1.000555554', 'sy': '0.997651517', 'sz': '1.221551729', 'threshold_x': '3222.783070679', 'threshold_z': '2521.993447571', 'outward_x': '0.616074013', 'outward_z': '-0.787688270', 'shell_width': '16.649244411', 'shell_depth': '12.508689702', 'ground_storey_height': '3.728223720', 'upper_storey_height': '3.102696219', 'storeys': '3', 'door_width': '2.261255551', 'door_height': '2.735560461', 'door_local_x': '0.000000000', 'door_local_z': '6.254344851', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=204
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
