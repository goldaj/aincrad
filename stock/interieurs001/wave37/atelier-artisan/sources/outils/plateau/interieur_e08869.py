"""E08869 — Maison-atelier de préparation des petites galettes à cercle de baies ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E08869', 'entrance_id': '108869', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+11', 'plan_x': '990.210000000', 'plan_z': '3188.170000000', 'game_x': '3824.209960938', 'game_y': '0.140000001', 'game_z': '2970.169921875', 'angle_rad': '2.590941261', 'sx': '1.119444472', 'sy': '1.041726112', 'sz': '1.021551726', 'threshold_x': '3821.473222656', 'threshold_z': '2965.712706299', 'outward_x': '-0.523242446', 'outward_z': '-0.852183866', 'shell_width': '18.627556015', 'shell_depth': '10.460689674', 'ground_storey_height': '3.988769284', 'upper_storey_height': '3.239768209', 'storeys': '2', 'door_width': '2.529944507', 'door_height': '2.856413000', 'door_local_x': '0.000000000', 'door_local_z': '5.230344837', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=251
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
