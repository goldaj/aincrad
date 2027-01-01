"""E06517 — Maison-atelier de peinture de petites coupelles à double bord festonné ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E06517', 'entrance_id': '106517', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+10', 'plan_x': '2288.040000000', 'plan_z': '2780.450000000', 'game_x': '5122.040039062', 'game_y': '0.639999986', 'game_z': '2562.449951172', 'angle_rad': '0.259704985', 'sx': '0.730000016', 'sy': '1.055720925', 'sz': '1.127586262', 'threshold_x': '5120.557496948', 'threshold_z': '2568.029591675', 'outward_x': '-0.256795441', 'outward_z': '0.966465779', 'shell_width': '12.147200264', 'shell_depth': '11.546483320', 'ground_storey_height': '4.042355423', 'upper_storey_height': '3.283292078', 'storeys': '2', 'door_width': '1.649800036', 'door_height': '2.894786777', 'door_local_x': '0.000000000', 'door_local_z': '5.773241660', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=106
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
