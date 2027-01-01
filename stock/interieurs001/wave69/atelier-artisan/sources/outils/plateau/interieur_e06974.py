"""E06974 — Maison-atelier de bourses à cordon central et trois pièces ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E06974', 'entrance_id': '106974', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+10', 'plan_x': '-1233.870000000', 'plan_z': '2857.460000000', 'game_x': '1600.130004883', 'game_y': '0.550000012', 'game_z': '2639.459960938', 'angle_rad': '2.790432398', 'sx': '1.244444436', 'sy': '1.119719028', 'sz': '1.018103452', 'threshold_x': '1598.336904907', 'threshold_z': '2634.565379639', 'outward_x': '-0.343987489', 'outward_z': '-0.938974231', 'shell_width': '20.707555415', 'shell_depth': '10.425379343', 'ground_storey_height': '4.020911031', 'upper_storey_height': '3.482326179', 'storeys': '3', 'door_width': '2.812444425', 'door_height': '3.070269576', 'door_local_x': '0.000000000', 'door_local_z': '5.212689672', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=186
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
