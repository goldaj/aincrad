"""E05651 — Maison-atelier de supports pour lampes à anneau et bras latéral ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E05651', 'entrance_id': '105651', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+09', 'plan_x': '-1736.140000000', 'plan_z': '2638.460000000', 'game_x': '1097.859985352', 'game_y': '0.819999993', 'game_z': '2420.459960938', 'angle_rad': '0.605454730', 'sx': '0.917222216', 'sy': '0.938814580', 'sz': '0.849137914', 'threshold_x': '1095.385617371', 'threshold_z': '2424.034734802', 'outward_x': '-0.569136034', 'outward_z': '0.822243379', 'shell_width': '15.262577680', 'shell_depth': '8.695172244', 'ground_storey_height': '3.371283158', 'upper_storey_height': '2.919713345', 'storeys': '3', 'door_width': '2.072922209', 'door_height': '2.574229580', 'door_local_x': '0.000000000', 'door_local_z': '4.347586122', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=58
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
