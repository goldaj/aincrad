"""E07884 — Maison-atelier de pots à fleurs à corolles latérales ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E07884', 'entrance_id': '107884', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+10', 'plan_x': '1173.870000000', 'plan_z': '3021.760000000', 'game_x': '4007.870117188', 'game_y': '0.344960004', 'game_z': '2803.760009766', 'angle_rad': '-0.174358381', 'sx': '0.981111139', 'sy': '1.009192228', 'sz': '1.083620693', 'threshold_x': '4008.832587585', 'threshold_z': '2809.224027100', 'outward_x': '0.173476283', 'outward_z': '0.984838047', 'shell_width': '16.325689350', 'shell_depth': '11.096275897', 'ground_storey_height': '3.624009292', 'upper_storey_height': '3.138587830', 'storeys': '3', 'door_width': '2.217311174', 'door_height': '2.767205090', 'door_local_x': '0.000000000', 'door_local_z': '5.548137948', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=203
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
