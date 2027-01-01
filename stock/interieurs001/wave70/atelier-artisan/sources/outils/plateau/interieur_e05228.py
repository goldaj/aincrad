"""E05228 — Maison-atelier de coffrets à façade à nervures rayonnantes ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E05228', 'entrance_id': '105228', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+17_+09', 'plan_x': '1689.700000000', 'plan_z': '2570.490000000', 'game_x': '4523.700195312', 'game_y': '0.909999967', 'game_z': '2352.489990234', 'angle_rad': '0.267908047', 'sx': '1.007777771', 'sy': '1.111785054', 'sz': '1.198275862', 'threshold_x': '4522.076125031', 'threshold_z': '2358.406301270', 'outward_x': '-0.264714691', 'outward_z': '0.964326777', 'shell_width': '16.769422114', 'shell_depth': '12.270344827', 'ground_storey_height': '3.992420130', 'upper_storey_height': '3.457651519', 'storeys': '3', 'door_width': '2.277577763', 'door_height': '3.048514619', 'door_local_x': '0.000000000', 'door_local_z': '6.135172414', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=98
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
