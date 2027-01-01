"""E05916 — Maison-atelier de pots à col incliné en gradins ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E05916', 'entrance_id': '105916', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+09', 'plan_x': '-1713.300000000', 'plan_z': '2681.510000000', 'game_x': '1120.699951172', 'game_y': '0.769999981', 'game_z': '2463.510009766', 'angle_rad': '-2.460041569', 'sx': '0.785555562', 'sy': '0.972098470', 'sz': '1.173275861', 'threshold_x': '1124.484459839', 'threshold_z': '2458.844860840', 'outward_x': '0.629998348', 'outward_z': '-0.776596473', 'shell_width': '13.071644555', 'shell_depth': '12.014344818', 'ground_storey_height': '3.632731981', 'upper_storey_height': '3.023226241', 'storeys': '3', 'door_width': '1.775355571', 'door_height': '2.665494004', 'door_local_x': '0.000000000', 'door_local_z': '6.007172409', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=162
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
