"""E06916 — Maison-atelier de bourses à rabat en pointe ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E06916', 'entrance_id': '106916', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+10', 'plan_x': '-2233.270000000', 'plan_z': '2847.480000000', 'game_x': '600.729980469', 'game_y': '0.560000002', 'game_z': '2629.479980469', 'angle_rad': '-3.129549883', 'sx': '1.245000042', 'sy': '0.962493837', 'sz': '0.969827584', 'threshold_x': '600.789777613', 'threshold_z': '2624.514823303', 'outward_x': '0.012042480', 'outward_z': '-0.999927487', 'shell_width': '20.716800705', 'shell_depth': '9.931034463', 'ground_storey_height': '3.685388901', 'upper_storey_height': '2.993355833', 'storeys': '2', 'door_width': '2.813700096', 'door_height': '2.639158101', 'door_local_x': '0.000000000', 'door_local_z': '4.965517232', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=128
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
