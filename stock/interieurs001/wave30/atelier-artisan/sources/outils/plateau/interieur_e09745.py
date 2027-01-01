"""E09745 — Maison-atelier de montage des petits plateaux pour cruche et coupe ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E09745', 'entrance_id': '109745', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+12', 'plan_x': '1034.290000000', 'plan_z': '3314.030000000', 'game_x': '3868.290039062', 'game_y': '-0.014119999', 'game_z': '3096.030029297', 'angle_rad': '2.538406861', 'sx': '1.053888917', 'sy': '1.051796556', 'sz': '0.879310326', 'threshold_x': '3865.736155090', 'threshold_z': '3092.322428894', 'outward_x': '-0.567268952', 'outward_z': '-0.823532596', 'shell_width': '17.536711577', 'shell_depth': '9.004137736', 'ground_storey_height': '3.777001431', 'upper_storey_height': '3.271087288', 'storeys': '3', 'door_width': '2.381788952', 'door_height': '2.884026155', 'door_local_x': '0.000000000', 'door_local_z': '4.502068868', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=364
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
