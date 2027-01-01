"""E09957 — Maison-atelier de maquettes de pontons à deux piliers et rambarde haute ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E09957', 'entrance_id': '109957', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+12_+12', 'plan_x': '248.830000000', 'plan_z': '3348.280000000', 'game_x': '3082.830078125', 'game_y': '-0.059999999', 'game_z': '3130.280029297', 'angle_rad': '-3.109304063', 'sx': '1.298333387', 'sy': '1.038769603', 'sz': '0.960344853', 'threshold_x': '3082.988812428', 'threshold_z': '3125.365626526', 'outward_x': '0.032282981', 'outward_z': '-0.999478769', 'shell_width': '21.604267564', 'shell_depth': '9.833931294', 'ground_storey_height': '3.730221644', 'upper_storey_height': '3.230573465', 'storeys': '3', 'door_width': '2.934233455', 'door_height': '2.848306251', 'door_local_x': '0.000000000', 'door_local_z': '4.916965647', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=382
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
