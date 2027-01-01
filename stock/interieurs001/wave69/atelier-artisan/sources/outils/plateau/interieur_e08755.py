"""E08755 — Maison-atelier de broches à trois perles en rangée ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E08755', 'entrance_id': '108755', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+21_+11', 'plan_x': '2601.120000000', 'plan_z': '3171.140000000', 'game_x': '5435.120117188', 'game_y': '0.159999996', 'game_z': '2953.139892578', 'angle_rad': '-2.519557286', 'sx': '0.792777770', 'sy': '1.037246108', 'sz': '1.210344837', 'threshold_x': '5438.731029968', 'threshold_z': '2948.103654785', 'outward_x': '0.582690497', 'outward_z': '-0.812694152', 'shell_width': '13.191822101', 'shell_depth': '12.393931131', 'ground_storey_height': '3.724750774', 'upper_storey_height': '3.225835396', 'storeys': '3', 'door_width': '1.791677761', 'door_height': '2.844128828', 'door_local_x': '0.000000000', 'door_local_z': '6.196965565', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=289
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
