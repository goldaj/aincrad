"""E07208 — Grenouillères et crochets de coffres ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E07208', 'entrance_id': '107208', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+10', 'plan_x': '-2012.630000000', 'plan_z': '2899.750000000', 'game_x': '821.369995117', 'game_y': '0.500000000', 'game_z': '2681.750000000', 'angle_rad': '2.977706244', 'sx': '1.264444460', 'sy': '1.001171708', 'sz': '1.047413741', 'threshold_x': '820.495040817', 'threshold_z': '2676.459099121', 'outward_x': '-0.163153764', 'outward_z': '-0.986600653', 'shell_width': '21.040355822', 'shell_depth': '10.725516703', 'ground_storey_height': '4.035723155', 'upper_storey_height': '3.113644012', 'storeys': '2', 'door_width': '2.857644481', 'door_height': '2.745212824', 'door_local_x': '0.000000000', 'door_local_z': '5.362758352', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=151
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
