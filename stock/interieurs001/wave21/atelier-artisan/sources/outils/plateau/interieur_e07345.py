"""E07345 — Maison-atelier de reliure des livrets de voyage ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E07345', 'entrance_id': '107345', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+10', 'plan_x': '-493.120000000', 'plan_z': '2923.140000000', 'game_x': '2340.879882812', 'game_y': '0.469439983', 'game_z': '2705.139892578', 'angle_rad': '-2.817135934', 'sx': '1.415555512', 'sy': '1.048335552', 'sz': '0.904310371', 'threshold_x': '2342.355920563', 'threshold_z': '2700.751401672', 'outward_x': '0.318793899', 'outward_z': '-0.947824061', 'shell_width': '23.554843724', 'shell_depth': '9.260138200', 'ground_storey_height': '4.014076829', 'upper_storey_height': '3.260323567', 'storeys': '2', 'door_width': '3.199155458', 'door_height': '2.874536084', 'door_local_x': '0.000000000', 'door_local_z': '4.630069100', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=202
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
