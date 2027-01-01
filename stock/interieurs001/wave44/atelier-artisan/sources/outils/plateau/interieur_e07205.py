"""E07205 — Maison-atelier de montage des petits supports de vases à traverses croisées ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E07205', 'entrance_id': '107205', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+10', 'plan_x': '1825.260000000', 'plan_z': '2898.610000000', 'game_x': '4659.259765625', 'game_y': '0.500000000', 'game_z': '2680.610107422', 'angle_rad': '-2.827782453', 'sx': '1.403888918', 'sy': '1.006798387', 'sz': '1.149137934', 'threshold_x': '4661.075940399', 'threshold_z': '2675.013850098', 'outward_x': '0.308684995', 'outward_z': '-0.951164325', 'shell_width': '23.360711601', 'shell_depth': '11.767172447', 'ground_storey_height': '3.615413006', 'upper_storey_height': '3.131142982', 'storeys': '3', 'door_width': '3.172788955', 'door_height': '2.760641176', 'door_local_x': '0.000000000', 'door_local_z': '5.883586223', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=192
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
