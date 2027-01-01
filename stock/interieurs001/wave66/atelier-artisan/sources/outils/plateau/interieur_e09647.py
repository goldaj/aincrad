"""E09647 — Maison-atelier de porte-linges à deux montants inclinés ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E09647', 'entrance_id': '109647', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+01_+12', 'plan_x': '-2355.180000000', 'plan_z': '3299.470000000', 'game_x': '478.820007324', 'game_y': '0.000000000', 'game_z': '3081.469970703', 'angle_rad': '0.307003406', 'sx': '0.935000012', 'sy': '1.089871287', 'sz': '0.911206893', 'threshold_x': '477.410113220', 'threshold_z': '3085.917212830', 'outward_x': '-0.302203514', 'outward_z': '0.953243430', 'shell_width': '15.558400197', 'shell_depth': '9.330758579', 'ground_storey_height': '4.072849001', 'upper_storey_height': '3.389499704', 'storeys': '3', 'door_width': '2.113100027', 'door_height': '2.988427070', 'door_local_x': '0.000000000', 'door_local_z': '4.665379290', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=341
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
