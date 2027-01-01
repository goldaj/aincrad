"""E09444 — Maison-atelier de supports de serviettes à traverse double en biais ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E09444', 'entrance_id': '109444', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+08_+11', 'plan_x': '-710.140000000', 'plan_z': '3271.340000000', 'game_x': '2123.860107422', 'game_y': '0.036640000', 'game_z': '3053.340087891', 'angle_rad': '0.350636657', 'sx': '1.251111080', 'sy': '1.079345345', 'sz': '0.974999982', 'threshold_x': '2122.145376434', 'threshold_z': '3058.028345642', 'outward_x': '-0.343495796', 'outward_z': '0.939154214', 'shell_width': '20.818488370', 'shell_depth': '9.983999820', 'ground_storey_height': '3.875929136', 'upper_storey_height': '3.356764024', 'storeys': '3', 'door_width': '2.827511041', 'door_height': '2.959564937', 'door_local_x': '0.000000000', 'door_local_z': '4.991999910', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=332
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
