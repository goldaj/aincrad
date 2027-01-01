"""E06004 — Maison-atelier de pots à bouche échancrée et deux collerettes ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E06004', 'entrance_id': '106004', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+05_+09', 'plan_x': '-1443.730000000', 'plan_z': '2695.040000000', 'game_x': '1390.270019531', 'game_y': '0.750000000', 'game_z': '2477.040039062', 'angle_rad': '0.397760542', 'sx': '1.126111069', 'sy': '0.994688570', 'sz': '0.829310334', 'threshold_x': '1388.625284882', 'threshold_z': '2480.954620667', 'outward_x': '-0.387354690', 'outward_z': '0.921930770', 'shell_width': '18.738488184', 'shell_depth': '8.492137823', 'ground_storey_height': '3.808662536', 'upper_storey_height': '3.093481454', 'storeys': '2', 'door_width': '2.545011015', 'door_height': '2.727436060', 'door_local_x': '0.000000000', 'door_local_z': '4.246068912', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=153
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
