"""E05425 — Maison-atelier de montage de dessous-de-plat à anneau et branches obliques ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E05425', 'entrance_id': '105425', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+09', 'plan_x': '1013.850000000', 'plan_z': '2601.650000000', 'game_x': '3847.850097656', 'game_y': '0.870000005', 'game_z': '2383.649902344', 'angle_rad': '-0.187099306', 'sx': '1.416111076', 'sy': '1.094442010', 'sz': '0.856896574', 'threshold_x': '3848.666179504', 'threshold_z': '2387.960645142', 'outward_x': '0.186009611', 'outward_z': '0.982547925', 'shell_width': '23.564088309', 'shell_depth': '8.774620915', 'ground_storey_height': '4.190618456', 'upper_storey_height': '3.403714651', 'storeys': '2', 'door_width': '3.200411032', 'door_height': '3.000959991', 'door_local_x': '0.000000000', 'door_local_z': '4.387310458', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=134
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
