"""E09937 — Clochettes des comptoirs ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E09937', 'entrance_id': '109937', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+12', 'plan_x': '1361.210000000', 'plan_z': '3345.060000000', 'game_x': '4195.209960938', 'game_y': '-0.058239996', 'game_z': '3127.060058594', 'angle_rad': '0.296182398', 'sx': '0.907777754', 'sy': '1.112916112', 'sz': '1.153448292', 'threshold_x': '4193.486271820', 'threshold_z': '3132.708568115', 'outward_x': '-0.291870967', 'outward_z': '0.956457703', 'shell_width': '15.105421823', 'shell_depth': '11.811310509', 'ground_storey_height': '4.158967510', 'upper_storey_height': '3.461169108', 'storeys': '3', 'door_width': '2.051577724', 'door_height': '3.051615979', 'door_local_x': '0.000000000', 'door_local_z': '5.905655255', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=362
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
