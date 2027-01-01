"""E09710 — Maison-atelier de montage des petits cadres à linge sur pieds ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E09710', 'entrance_id': '109710', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+19_+12', 'plan_x': '2048.650000000', 'plan_z': '3307.930000000', 'game_x': '4882.649902344', 'game_y': '-0.010000000', 'game_z': '3089.929931641', 'angle_rad': '-0.512777714', 'sx': '1.373333336', 'sy': '1.063961148', 'sz': '0.875862063', 'threshold_x': '4884.849954071', 'threshold_z': '3093.837583008', 'outward_x': '0.490599595', 'outward_z': '0.871385126', 'shell_width': '22.852266712', 'shell_depth': '8.968827529', 'ground_storey_height': '3.820684483', 'upper_storey_height': '3.308919171', 'storeys': '3', 'door_width': '3.103733340', 'door_height': '2.917381469', 'door_local_x': '0.000000000', 'door_local_z': '4.484413764', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=307
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
