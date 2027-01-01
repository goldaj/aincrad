"""E06404 — Atelier des jarres hautes à stries de tour ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E06404', 'entrance_id': '106404', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+08_+09', 'plan_x': '-557.190000000', 'plan_z': '2761.480000000', 'game_x': '2276.810058594', 'game_y': '0.669999957', 'game_z': '2543.479980469', 'angle_rad': '0.651880440', 'sx': '0.948888891', 'sy': '1.028563619', 'sz': '0.841379307', 'threshold_x': '2274.196554565', 'threshold_z': '2546.904490967', 'outward_x': '-0.606682323', 'outward_z': '0.794944375', 'shell_width': '15.789511146', 'shell_depth': '8.615724104', 'ground_storey_height': '3.938370096', 'upper_storey_height': '3.198832854', 'storeys': '2', 'door_width': '2.144488894', 'door_height': '2.820321442', 'door_local_x': '0.000000000', 'door_local_z': '4.307862052', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=79
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
