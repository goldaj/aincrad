"""E09188 — Atelier des petites figurines de moutons en bois ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E09188', 'entrance_id': '109188', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+11', 'plan_x': '950.990000000', 'plan_z': '3234.520000000', 'game_x': '3784.989990234', 'game_y': '0.079999998', 'game_z': '3016.520019531', 'angle_rad': '2.561794280', 'sx': '1.381666649', 'sy': '1.020515203', 'sz': '1.016379341', 'threshold_x': '3782.139026794', 'threshold_z': '3012.166608276', 'outward_x': '-0.547855272', 'outward_z': '-0.836573129', 'shell_width': '22.990933047', 'shell_depth': '10.407724456', 'ground_storey_height': '3.907552714', 'upper_storey_height': '3.173802283', 'storeys': '2', 'door_width': '3.122566628', 'door_height': '2.798252688', 'door_local_x': '0.000000000', 'door_local_z': '5.203862228', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=334
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
