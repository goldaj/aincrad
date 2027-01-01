"""E09550 — Maison-atelier des mosaïstes de rosaces domestiques ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E09550', 'entrance_id': '109550', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+11', 'plan_x': '-2554.200000000', 'plan_z': '3284.310000000', 'game_x': '279.799987793', 'game_y': '0.014760000', 'game_z': '3066.310058594', 'angle_rad': '0.601265940', 'sx': '1.094999980', 'sy': '0.949299634', 'sz': '0.963793084', 'threshold_x': '277.008537903', 'threshold_z': '3070.379246216', 'outward_x': '-0.565686846', 'outward_z': '0.824620151', 'shell_width': '18.220799675', 'shell_depth': '9.869241185', 'ground_storey_height': '3.547532730', 'upper_storey_height': '2.952321860', 'storeys': '3', 'door_width': '2.474699956', 'door_height': '2.602979595', 'door_local_x': '0.000000000', 'door_local_z': '4.934620593', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=319
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
