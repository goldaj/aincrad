"""E08835 — Petits motifs de façades en bois ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E08835', 'entrance_id': '108835', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+11', 'plan_x': '-2184.420000000', 'plan_z': '3182.770000000', 'game_x': '649.580017090', 'game_y': '0.149999991', 'game_z': '2964.770019531', 'angle_rad': '0.338419345', 'sx': '1.240555550', 'sy': '1.077521920', 'sz': '0.996551745', 'threshold_x': '647.886056519', 'threshold_z': '2969.582962646', 'outward_x': '-0.331996506', 'outward_z': '0.943280616', 'shell_width': '20.642844357', 'shell_depth': '10.204689872', 'ground_storey_height': '3.869381215', 'upper_storey_height': '3.351093172', 'storeys': '3', 'door_width': '2.803655544', 'door_height': '2.954565105', 'door_local_x': '0.000000000', 'door_local_z': '5.102344936', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=239
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
