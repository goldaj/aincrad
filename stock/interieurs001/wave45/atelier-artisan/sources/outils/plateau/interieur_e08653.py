"""E08653 — Maison-atelier de montage des étuis à bride plate et boucle ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E08653', 'entrance_id': '108653', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+11', 'plan_x': '2112.420000000', 'plan_z': '3155.090000000', 'game_x': '4946.419921875', 'game_y': '0.179999992', 'game_z': '2937.090087891', 'angle_rad': '2.652725906', 'sx': '0.706111104', 'sy': '1.046520948', 'sz': '1.088793080', 'threshold_x': '4943.801936951', 'threshold_z': '2932.168446960', 'outward_x': '-0.469625681', 'outward_z': '-0.882865630', 'shell_width': '11.749688774', 'shell_depth': '11.149241142', 'ground_storey_height': '4.007128711', 'upper_storey_height': '3.254680150', 'storeys': '2', 'door_width': '1.595811096', 'door_height': '2.869560441', 'door_local_x': '0.000000000', 'door_local_z': '5.574620571', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=251
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
