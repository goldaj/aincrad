"""E08292 — Maison-atelier de plateaux avec coupe et deux fruits ovales ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E08292', 'entrance_id': '108292', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+11', 'plan_x': '2187.510000000', 'plan_z': '3096.280000000', 'game_x': '5021.509765625', 'game_y': '0.250000000', 'game_z': '2878.280029297', 'angle_rad': '2.655867505', 'sx': '0.991111105', 'sy': '1.101795197', 'sz': '0.909482739', 'threshold_x': '5019.335855713', 'threshold_z': '2874.162070007', 'outward_x': '-0.466849758', 'outward_z': '-0.884336646', 'shell_width': '16.492088790', 'shell_depth': '9.313103246', 'ground_storey_height': '3.956546551', 'upper_storey_height': '3.426583061', 'storeys': '3', 'door_width': '2.239911098', 'door_height': '3.021122429', 'door_local_x': '0.000000000', 'door_local_z': '4.656551623', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=267
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
