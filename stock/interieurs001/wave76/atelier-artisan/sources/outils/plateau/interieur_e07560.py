"""E07560 — Maison-atelier de paquets à ficelage en losange et sceau ovale ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E07560', 'entrance_id': '107560', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+10', 'plan_x': '1323.150000000', 'plan_z': '2959.200000000', 'game_x': '4157.149902344', 'game_y': '0.419999987', 'game_z': '2741.199951172', 'angle_rad': '-0.221133216', 'sx': '1.093333304', 'sy': '1.133799911', 'sz': '1.238793145', 'threshold_x': '4158.541063538', 'threshold_z': '2747.388126221', 'outward_x': '0.219335386', 'outward_z': '0.975649521', 'shell_width': '18.193066174', 'shell_depth': '12.685241803', 'ground_storey_height': '4.071475479', 'upper_storey_height': '3.526117722', 'storeys': '3', 'door_width': '2.470933266', 'door_height': '3.108879355', 'door_local_x': '0.000000000', 'door_local_z': '6.342620902', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=234
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
