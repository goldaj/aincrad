"""E08492 — Maison-atelier de préparation de petites galettes à graines en croix ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E08492', 'entrance_id': '108492', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+17_+11', 'plan_x': '1743.670000000', 'plan_z': '3129.420000000', 'game_x': '4577.669921875', 'game_y': '0.209999993', 'game_z': '2911.419921875', 'angle_rad': '0.394444438', 'sx': '1.421666625', 'sy': '1.064182997', 'sz': '1.256034541', 'threshold_x': '4575.198558350', 'threshold_z': '2917.356991577', 'outward_x': '-0.384295347', 'outward_z': '0.923210207', 'shell_width': '23.656532641', 'shell_depth': '12.861793704', 'ground_storey_height': '4.074756695', 'upper_storey_height': '3.309609120', 'storeys': '2', 'door_width': '3.212966573', 'door_height': '2.917989777', 'door_local_x': '0.000000000', 'door_local_z': '6.430896852', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=262
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
