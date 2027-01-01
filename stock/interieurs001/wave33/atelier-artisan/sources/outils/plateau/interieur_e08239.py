"""E08239 — Maison-atelier de préparation des petits pains saupoudrés de graines ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E08239', 'entrance_id': '108239', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+11', 'plan_x': '1898.870000000', 'plan_z': '3085.420000000', 'game_x': '4732.870117188', 'game_y': '0.260319978', 'game_z': '2867.419921875', 'angle_rad': '-2.737374383', 'sx': '0.982777768', 'sy': '1.031152964', 'sz': '1.119827584', 'threshold_x': '4735.125110321', 'threshold_z': '2862.148468018', 'outward_x': '0.393300151', 'outward_z': '-0.919410132', 'shell_width': '16.353422057', 'shell_depth': '11.467034456', 'ground_storey_height': '3.702870292', 'upper_storey_height': '3.206885717', 'storeys': '3', 'door_width': '2.221077755', 'door_height': '2.827421426', 'door_local_x': '0.000000000', 'door_local_z': '5.733517228', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=289
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
