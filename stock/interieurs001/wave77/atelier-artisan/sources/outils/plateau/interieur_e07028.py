"""E07028 — Maison-atelier de tasses à doubles pieds annulaires et anse oblongue ; invention non canonique, recette métier v77."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v77 import construire_candidat,run
ROW={'origin': 'E07028', 'entrance_id': '107028', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+10', 'plan_x': '750.800000000', 'plan_z': '2867.140000000', 'game_x': '3584.800048828', 'game_y': '0.533439994', 'game_z': '2649.139892578', 'angle_rad': '-0.506669087', 'sx': '1.421666700', 'sy': '1.072141767', 'sz': '1.161206957', 'threshold_x': '3587.685148315', 'threshold_z': '2654.338328857', 'outward_x': '0.485267508', 'outward_z': '0.874365739', 'shell_width': '23.656533884', 'shell_depth': '11.890759236', 'ground_storey_height': '3.850061084', 'upper_storey_height': '3.334360894', 'storeys': '3', 'door_width': '3.212966741', 'door_height': '2.939812724', 'door_local_x': '0.000000000', 'door_local_z': '5.945379618', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=121
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
