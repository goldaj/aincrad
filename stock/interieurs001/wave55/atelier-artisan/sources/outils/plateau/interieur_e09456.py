"""E09456 — Maison-atelier de maquettes de petites tours à galeries ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E09456', 'entrance_id': '109456', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+19_+11', 'plan_x': '2032.730000000', 'plan_z': '3272.900000000', 'game_x': '4866.729980469', 'game_y': '0.030399999', 'game_z': '3054.899902344', 'angle_rad': '-0.518362784', 'sx': '1.419999975', 'sy': '0.956875265', 'sz': '0.842241391', 'threshold_x': '4868.866534882', 'threshold_z': '3058.645681152', 'outward_x': '0.495458665', 'outward_z': '0.868631516', 'shell_width': '23.628799578', 'shell_depth': '8.624551847', 'ground_storey_height': '3.575842864', 'upper_storey_height': '2.975882073', 'storeys': '3', 'door_width': '3.209199943', 'door_height': '2.623751976', 'door_local_x': '0.000000000', 'door_local_z': '4.312275924', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=322
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
