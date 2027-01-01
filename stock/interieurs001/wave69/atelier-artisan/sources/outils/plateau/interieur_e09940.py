"""E09940 — Maison-atelier de maquettes de pontons à deux piliers et quatre traverses ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E09940', 'entrance_id': '109940', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+19_+12', 'plan_x': '2044.900000000', 'plan_z': '3345.480000000', 'game_x': '4878.899902344', 'game_y': '-0.059919998', 'game_z': '3127.479980469', 'angle_rad': '-0.463210352', 'sx': '1.207777791', 'sy': '1.107980609', 'sz': '1.021551721', 'threshold_x': '4881.236938019', 'threshold_z': '3132.159165344', 'outward_x': '0.446822459', 'outward_z': '0.894622653', 'shell_width': '20.097422442', 'shell_depth': '10.460689623', 'ground_storey_height': '4.140523536', 'upper_storey_height': '3.445819694', 'storeys': '3', 'door_width': '2.729577808', 'door_height': '3.038082830', 'door_local_x': '0.000000000', 'door_local_z': '5.230344811', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=365
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
