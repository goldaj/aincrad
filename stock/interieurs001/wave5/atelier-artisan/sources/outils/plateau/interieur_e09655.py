"""E09655 — Porte-bougies de voyage ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E09655', 'entrance_id': '109655', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+06_+12', 'plan_x': '-1267.560000000', 'plan_z': '3300.670000000', 'game_x': '1566.439941406', 'game_y': '0.000000000', 'game_z': '3082.669921875', 'angle_rad': '2.715208709', 'sx': '1.247222163', 'sy': '1.133670449', 'sz': '1.001724144', 'threshold_x': '1564.318754730', 'threshold_z': '3078.000292358', 'outward_x': '-0.413581214', 'outward_z': '-0.910467232', 'shell_width': '20.753776789', 'shell_depth': '10.257655236', 'ground_storey_height': '4.071010583', 'upper_storey_height': '3.525715097', 'storeys': '3', 'door_width': '2.818722088', 'door_height': '3.108524372', 'door_local_x': '0.000000000', 'door_local_z': '5.128827618', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=349
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
