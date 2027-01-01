"""E06541 — Maison-atelier de tressage des rubans à deux nœuds ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E06541', 'entrance_id': '106541', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+19_+10', 'plan_x': '2166.820000000', 'plan_z': '2784.530000000', 'game_x': '5000.819824219', 'game_y': '0.633880019', 'game_z': '2566.530029297', 'angle_rad': '0.314508328', 'sx': '1.388888874', 'sy': '0.971619487', 'sz': '0.929310341', 'threshold_x': '4999.347920532', 'threshold_z': '2571.054708252', 'outward_x': '-0.309348954', 'outward_z': '0.950948592', 'shell_width': '23.111110858', 'shell_depth': '9.516137895', 'ground_storey_height': '3.630942022', 'upper_storey_height': '3.021736604', 'storeys': '3', 'door_width': '3.138888855', 'door_height': '2.664180633', 'door_local_x': '0.000000000', 'door_local_z': '4.758068947', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=152
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
