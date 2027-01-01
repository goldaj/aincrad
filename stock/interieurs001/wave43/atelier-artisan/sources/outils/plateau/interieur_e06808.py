"""E06808 — Maison-atelier de tressage des rubans à boucle opposée ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E06808', 'entrance_id': '106808', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+10', 'plan_x': '1968.020000000', 'plan_z': '2828.380000000', 'game_x': '4802.020019531', 'game_y': '0.579999983', 'game_z': '2610.379882812', 'angle_rad': '0.217293482', 'sx': '1.327777782', 'sy': '1.020018101', 'sz': '0.881034468', 'threshold_x': '4801.047526398', 'threshold_z': '2614.784703369', 'outward_x': '-0.215587543', 'outward_z': '0.976484517', 'shell_width': '22.094222301', 'shell_depth': '9.021792955', 'ground_storey_height': '4.111692964', 'upper_storey_height': '3.172256293', 'storeys': '2', 'door_width': '3.000777788', 'door_height': '2.796889632', 'door_local_x': '0.000000000', 'door_local_z': '4.510896478', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=139
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
