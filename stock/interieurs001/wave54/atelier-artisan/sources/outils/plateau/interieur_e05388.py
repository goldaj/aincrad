"""E05388 — Maison-atelier de montage de petits bancs à pieds doubles ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E05388', 'entrance_id': '105388', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+16_+09', 'plan_x': '1344.610000000', 'plan_z': '2595.530000000', 'game_x': '4178.609863281', 'game_y': '0.870000005', 'game_z': '2377.530029297', 'angle_rad': '-0.132819554', 'sx': '1.233333295', 'sy': '1.057697296', 'sz': '1.156034525', 'threshold_x': '4179.393699112', 'threshold_z': '2383.396795044', 'outward_x': '0.132429386', 'outward_z': '0.991192442', 'shell_width': '20.522666034', 'shell_depth': '11.837793534', 'ground_storey_height': '4.049922947', 'upper_storey_height': '3.289438591', 'storeys': '2', 'door_width': '2.787333247', 'door_height': '2.900205986', 'door_local_x': '0.000000000', 'door_local_z': '5.918896767', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=53
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
