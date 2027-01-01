"""E06971 — Atelier des bandes de col à trois plis ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E06971', 'entrance_id': '106971', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+10', 'plan_x': '921.780000000', 'plan_z': '2856.800000000', 'game_x': '3755.780029297', 'game_y': '0.550000012', 'game_z': '2638.800048828', 'angle_rad': '2.612059761', 'sx': '1.213888853', 'sy': '0.982384980', 'sz': '1.175862028', 'threshold_x': '3752.738936157', 'threshold_z': '2633.604172363', 'outward_x': '-0.505130262', 'outward_z': '-0.863043115', 'shell_width': '20.199110506', 'shell_depth': '12.040827168', 'ground_storey_height': '3.761552087', 'upper_storey_height': '3.055217287', 'storeys': '2', 'door_width': '2.743388807', 'door_height': '2.693699614', 'door_local_x': '0.000000000', 'door_local_z': '6.020413584', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=194
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
