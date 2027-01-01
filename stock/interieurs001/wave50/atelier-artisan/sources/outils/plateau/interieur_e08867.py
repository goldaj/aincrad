"""E08867 — Maison-atelier de montage des sacoches à rabats en deux arcs ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E08867', 'entrance_id': '108867', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+04_+11', 'plan_x': '-1665.750000000', 'plan_z': '3188.090000000', 'game_x': '1168.250000000', 'game_y': '0.140000001', 'game_z': '2970.090087891', 'angle_rad': '0.119729577', 'sx': '1.068888944', 'sy': '0.985184312', 'sz': '0.828448280', 'threshold_x': '1167.743360863', 'threshold_z': '2974.301376953', 'outward_x': '-0.119443724', 'outward_z': '0.992840973', 'shell_width': '17.786312036', 'shell_depth': '8.483310388', 'ground_storey_height': '3.681633773', 'upper_storey_height': '3.063923210', 'storeys': '3', 'door_width': '2.415689014', 'door_height': '2.701375383', 'door_local_x': '0.000000000', 'door_local_z': '4.241655194', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=282
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
