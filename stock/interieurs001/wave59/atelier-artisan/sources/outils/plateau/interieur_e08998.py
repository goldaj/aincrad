"""E08998 — Maison-atelier de maquettes de pavillons à poutre double ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E08998', 'entrance_id': '108998', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+11', 'plan_x': '-681.980000000', 'plan_z': '3207.620000000', 'game_x': '2152.020019531', 'game_y': '0.109999999', 'game_z': '2989.620117188', 'angle_rad': '0.364773820', 'sx': '1.246111121', 'sy': '0.992463231', 'sz': '1.155172427', 'threshold_x': '2149.910098724', 'threshold_z': '2995.145453491', 'outward_x': '-0.356738006', 'outward_z': '0.934204472', 'shell_width': '20.735289048', 'shell_depth': '11.828965649', 'ground_storey_height': '3.563935463', 'upper_storey_height': '3.086560649', 'storeys': '3', 'door_width': '2.816211133', 'door_height': '2.721334180', 'door_local_x': '0.000000000', 'door_local_z': '5.914482824', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=349
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
