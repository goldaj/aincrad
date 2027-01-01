"""E07195 — Maison-atelier de paquets à corde latérale et cachet carré ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E07195', 'entrance_id': '107195', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+10', 'plan_x': '-2098.300000000', 'plan_z': '2897.200000000', 'game_x': '735.700012207', 'game_y': '0.500000000', 'game_z': '2679.199951172', 'angle_rad': '-3.108954997', 'sx': '0.817222225', 'sy': '1.116178751', 'sz': '1.078448285', 'threshold_x': '735.880194111', 'threshold_z': '2673.681236572', 'outward_x': '0.032631862', 'outward_z': '-0.999467439', 'shell_width': '13.598577827', 'shell_depth': '11.043310437', 'ground_storey_height': '4.171159992', 'upper_storey_height': '3.471315916', 'storeys': '3', 'door_width': '1.846922229', 'door_height': '3.060562135', 'door_local_x': '0.000000000', 'door_local_z': '5.521655218', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=160
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
