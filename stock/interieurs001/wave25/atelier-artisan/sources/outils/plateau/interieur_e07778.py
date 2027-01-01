"""E07778 — Maison-atelier de assemblage des petits carnets à coin renforcé ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E07778', 'entrance_id': '107778', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+09_+10', 'plan_x': '-373.250000000', 'plan_z': '3002.050000000', 'game_x': '2460.750000000', 'game_y': '0.370000005', 'game_z': '2784.050048828', 'angle_rad': '0.398109579', 'sx': '1.112222266', 'sy': '0.999913990', 'sz': '1.081896568', 'threshold_x': '2458.602539673', 'threshold_z': '2789.156160278', 'outward_x': '-0.387676454', 'outward_z': '0.921795513', 'shell_width': '18.507378514', 'shell_depth': '11.078620853', 'ground_storey_height': '3.736678582', 'upper_storey_height': '3.109732510', 'storeys': '3', 'door_width': '2.513622322', 'door_height': '2.741764162', 'door_local_x': '0.000000000', 'door_local_z': '5.539310426', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=150
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
