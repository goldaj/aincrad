"""E06996 — Maison-atelier de miniatures de pupitres à double traverse ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E06996', 'entrance_id': '106996', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+03_+10', 'plan_x': '-1891.440000000', 'plan_z': '2862.210000000', 'game_x': '942.559997559', 'game_y': '0.543159962', 'game_z': '2644.209960938', 'angle_rad': '0.657814586', 'sx': '0.991666691', 'sy': '1.084807158', 'sz': '1.064655143', 'threshold_x': '939.227295532', 'threshold_z': '2648.523529358', 'outward_x': '-0.611388929', 'outward_z': '0.791330258', 'shell_width': '16.501333734', 'shell_depth': '10.902068669', 'ground_storey_height': '4.153726606', 'upper_storey_height': '3.373750260', 'storeys': '2', 'door_width': '2.241166721', 'door_height': '2.974541226', 'door_local_x': '0.000000000', 'door_local_z': '5.451034334', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=166
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
