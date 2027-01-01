"""E09706 — Maison-atelier de montage des petites broches à trois grains ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E09706', 'entrance_id': '109706', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+12', 'plan_x': '1851.270000000', 'plan_z': '3307.530000000', 'game_x': '4685.270019531', 'game_y': '-0.010000000', 'game_z': '3089.530029297', 'angle_rad': '-2.735105482', 'sx': '0.934444466', 'sy': '1.121927977', 'sz': '0.860344841', 'threshold_x': '4687.011677704', 'threshold_z': '3085.484000549', 'outward_x': '0.395385187', 'outward_z': '-0.918515407', 'shell_width': '15.549155916', 'shell_depth': '8.809931173', 'ground_storey_height': '4.028843364', 'upper_storey_height': '3.489196007', 'storeys': '3', 'door_width': '2.111844493', 'door_height': '3.076326512', 'door_local_x': '0.000000000', 'door_local_z': '4.404965586', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=281
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
