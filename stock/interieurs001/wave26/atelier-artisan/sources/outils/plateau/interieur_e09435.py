"""E09435 — Maison-atelier de finition des porte-jetons cachés sous une boucle ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E09435', 'entrance_id': '109435', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+11', 'plan_x': '-582.820000000', 'plan_z': '3270.180000000', 'game_x': '2251.179931641', 'game_y': '0.039999999', 'game_z': '3052.179931641', 'angle_rad': '0.329867210', 'sx': '0.767222242', 'sy': '0.963816881', 'sz': '1.168103429', 'threshold_x': '2249.242682037', 'threshold_z': '3057.838174438', 'outward_x': '-0.323917400', 'outward_z': '0.946085365', 'shell_width': '12.766578105', 'shell_depth': '11.961379115', 'ground_storey_height': '3.690454838', 'upper_storey_height': '2.997470500', 'storeys': '2', 'door_width': '1.733922267', 'door_height': '2.642785888', 'door_local_x': '0.000000000', 'door_local_z': '5.980689558', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=279
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
