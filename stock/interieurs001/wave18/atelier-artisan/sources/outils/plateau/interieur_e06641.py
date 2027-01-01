"""E06641 — Atelier des semis à coupelles jumelles ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E06641', 'entrance_id': '106641', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+10', 'plan_x': '742.000000000', 'plan_z': '2800.920000000', 'game_x': '3576.000000000', 'game_y': '0.620000005', 'game_z': '2582.919921875', 'angle_rad': '-0.551698583', 'sx': '0.954444438', 'sy': '1.152019262', 'sz': '0.846551721', 'threshold_x': '3578.271779938', 'threshold_z': '2586.611203613', 'outward_x': '0.524134557', 'outward_z': '0.851635465', 'shell_width': '15.881955452', 'shell_depth': '8.668689626', 'ground_storey_height': '4.136901171', 'upper_storey_height': '3.582779906', 'storeys': '3', 'door_width': '2.157044430', 'door_height': '3.158836817', 'door_local_x': '0.000000000', 'door_local_z': '4.334344813', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=210
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
