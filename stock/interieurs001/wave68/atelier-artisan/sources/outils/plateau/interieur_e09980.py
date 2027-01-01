"""E09980 — Maison-atelier de maquettes de pontons à deux piliers et poutres parallèles ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E09980', 'entrance_id': '109980', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+12', 'plan_x': '-1409.250000000', 'plan_z': '3351.360000000', 'game_x': '1424.750000000', 'game_y': '-0.059999999', 'game_z': '3133.360107422', 'angle_rad': '-0.270526012', 'sx': '0.944444465', 'sy': '1.115102410', 'sz': '0.996551731', 'threshold_x': '1426.113542328', 'threshold_z': '3138.276882324', 'outward_x': '0.267238355', 'outward_z': '0.963630459', 'shell_width': '15.715555897', 'shell_depth': '10.204689730', 'ground_storey_height': '4.004332755', 'upper_storey_height': '3.467968496', 'storeys': '3', 'door_width': '2.134444491', 'door_height': '3.057610809', 'door_local_x': '0.000000000', 'door_local_z': '5.102344865', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=405
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
