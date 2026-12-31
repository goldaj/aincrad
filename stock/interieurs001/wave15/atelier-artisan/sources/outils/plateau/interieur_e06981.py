"""E06981 — Atelier des cartes à enveloppe de tissu ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E06981', 'entrance_id': '106981', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+10', 'plan_x': '-700.480000000', 'plan_z': '2859.310000000', 'game_x': '2133.520019531', 'game_y': '0.550000012', 'game_z': '2641.310058594', 'angle_rad': '-2.697580918', 'sx': '1.248888890', 'sy': '0.967266202', 'sz': '1.120689710', 'threshold_x': '2135.984837799', 'threshold_z': '2636.128502197', 'outward_x': '0.429565653', 'outward_z': '-0.903035631', 'shell_width': '20.781511130', 'shell_depth': '11.475862631', 'ground_storey_height': '3.899050060', 'upper_storey_height': '3.008197888', 'storeys': '2', 'door_width': '2.822488891', 'door_height': '2.652243926', 'door_local_x': '0.000000000', 'door_local_z': '5.737931316', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=248
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
