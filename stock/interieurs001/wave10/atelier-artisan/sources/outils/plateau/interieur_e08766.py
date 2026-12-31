"""E08766 — Atelier des pochettes à cartes à rabat ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E08766', 'entrance_id': '108766', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+00_+11', 'plan_x': '-2591.320000000', 'plan_z': '3172.090000000', 'game_x': '242.679992676', 'game_y': '0.159999996', 'game_z': '2954.090087891', 'angle_rad': '-2.632829155', 'sx': '0.908333327', 'sy': '1.079482436', 'sz': '1.062931027', 'threshold_x': '245.330879211', 'threshold_z': '2949.337150269', 'outward_x': '0.487097724', 'outward_z': '-0.873347472', 'shell_width': '15.114666560', 'shell_depth': '10.884413712', 'ground_storey_height': '4.133338248', 'upper_storey_height': '3.357190377', 'storeys': '2', 'door_width': '2.052833319', 'door_height': '2.959940840', 'door_local_x': '0.000000000', 'door_local_z': '5.442206856', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=289
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
