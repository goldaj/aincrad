"""E05381 — Maison-atelier de coffrets à devanture à trois barres courbes ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E05381', 'entrance_id': '105381', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+06_+09', 'plan_x': '-1202.540000000', 'plan_z': '2593.890000000', 'game_x': '1631.459960938', 'game_y': '0.876439989', 'game_z': '2375.889892578', 'angle_rad': '0.084997532', 'sx': '0.889444447', 'sy': '1.055496573', 'sz': '0.991379294', 'threshold_x': '1631.029044495', 'threshold_z': '2380.947430115', 'outward_x': '-0.084895224', 'outward_z': '0.996389884', 'shell_width': '14.800355591', 'shell_depth': '10.151723975', 'ground_storey_height': '3.790288195', 'upper_storey_height': '3.282594343', 'storeys': '3', 'door_width': '2.010144449', 'door_height': '2.894171604', 'door_local_x': '0.000000000', 'door_local_z': '5.075861987', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=57
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
