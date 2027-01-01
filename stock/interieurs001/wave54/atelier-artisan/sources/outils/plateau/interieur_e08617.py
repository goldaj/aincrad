"""E08617 — Maison-atelier de figurines d’oiseaux à ailes ouvertes ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E08617', 'entrance_id': '108617', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+01_+11', 'plan_x': '-2330.500000000', 'plan_z': '3149.190000000', 'game_x': '503.500000000', 'game_y': '0.189999998', 'game_z': '2931.189941406', 'angle_rad': '0.386066846', 'sx': '0.825555548', 'sy': '1.154103994', 'sz': '1.053448248', 'threshold_x': '501.469031830', 'threshold_z': '2936.186608582', 'outward_x': '-0.376547674', 'outward_z': '0.926397242', 'shell_width': '13.737244323', 'shell_depth': '10.787310057', 'ground_storey_height': '4.144387444', 'upper_storey_height': '3.589263422', 'storeys': '3', 'door_width': '1.865755539', 'door_height': '3.164553153', 'door_local_x': '0.000000000', 'door_local_z': '5.393655029', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=334
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
