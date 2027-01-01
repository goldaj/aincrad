"""E07151 — Maison-atelier de paquets à cordon en deux triangles ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E07151', 'entrance_id': '107151', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+20_+10', 'plan_x': '2350.530000000', 'plan_z': '2889.880000000', 'game_x': '5184.529785156', 'game_y': '0.509999990', 'game_z': '2671.879882812', 'angle_rad': '-2.900737199', 'sx': '0.783888864', 'sy': '1.022073150', 'sz': '1.036206897', 'threshold_x': '5185.795295639', 'threshold_z': '2666.727647095', 'outward_x': '0.238533475', 'outward_z': '-0.971134276', 'shell_width': '13.043910693', 'shell_depth': '10.610758630', 'ground_storey_height': '3.819487360', 'upper_storey_height': '3.178647496', 'storeys': '3', 'door_width': '1.771588832', 'door_height': '2.802524576', 'door_local_x': '0.000000000', 'door_local_z': '5.305379315', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=213
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
