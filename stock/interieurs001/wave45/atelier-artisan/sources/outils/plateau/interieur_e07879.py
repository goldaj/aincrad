"""E07879 — Maison-atelier de préparation des pots à feuilles triangulées ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E07879', 'entrance_id': '107879', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+13_+10', 'plan_x': '643.700000000', 'plan_z': '3020.680000000', 'game_x': '3477.699951172', 'game_y': '0.349280000', 'game_z': '2802.679931641', 'angle_rad': '2.913827181', 'sx': '0.858333332', 'sy': '1.062650800', 'sz': '0.847413794', 'threshold_x': '3476.720253983', 'threshold_z': '2798.453228455', 'outward_x': '-0.225801272', 'outward_z': '-0.974173386', 'shell_width': '14.282666636', 'shell_depth': '8.677517250', 'ground_storey_height': '4.068889912', 'upper_storey_height': '3.304843987', 'storeys': '2', 'door_width': '1.939833329', 'door_height': '2.913788493', 'door_local_x': '0.000000000', 'door_local_z': '4.338758625', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=198
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
