"""E07064 — Maison-atelier de paquets à fermeture en trois plis ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E07064', 'entrance_id': '107064', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+10', 'plan_x': '1337.650000000', 'plan_z': '2873.600000000', 'game_x': '4171.649902344', 'game_y': '0.527599990', 'game_z': '2655.600097656', 'angle_rad': '2.891486987', 'sx': '0.708888901', 'sy': '1.088230371', 'sz': '0.980172440', 'threshold_x': '4170.407795944', 'threshold_z': '2650.737758484', 'outward_x': '-0.247506340', 'outward_z': '-0.968886274', 'shell_width': '11.795911315', 'shell_depth': '10.036965784', 'ground_storey_height': '3.907835264', 'upper_storey_height': '3.384396455', 'storeys': '3', 'door_width': '1.602088917', 'door_height': '2.983927679', 'door_local_x': '0.000000000', 'door_local_z': '5.018482892', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=223
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
