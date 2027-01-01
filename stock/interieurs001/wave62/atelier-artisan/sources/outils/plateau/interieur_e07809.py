"""E07809 — Maison-atelier de porte-registres à deux traverses en biais ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E07809', 'entrance_id': '107809', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+10', 'plan_x': '856.560000000', 'plan_z': '3005.880000000', 'game_x': '3690.560058594', 'game_y': '0.359999985', 'game_z': '2787.879882812', 'angle_rad': '3.012961893', 'sx': '1.306666689', 'sy': '1.064276814', 'sz': '0.852586222', 'threshold_x': '3690.000101395', 'threshold_z': '2783.550704956', 'outward_x': '-0.128276336', 'outward_z': '-0.991738464', 'shell_width': '21.742933703', 'shell_depth': '8.730482914', 'ground_storey_height': '3.977202456', 'upper_storey_height': '3.309900893', 'storeys': '3', 'door_width': '2.953066717', 'door_height': '2.918247025', 'door_local_x': '0.000000000', 'door_local_z': '4.365241457', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=203
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
