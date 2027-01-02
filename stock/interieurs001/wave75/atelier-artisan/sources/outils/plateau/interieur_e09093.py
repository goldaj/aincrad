"""E09093 — Maison-atelier de maquettes de pontons à deux piliers et rampe en deux arches ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E09093', 'entrance_id': '109093', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+05_+11', 'plan_x': '-1367.550000000', 'plan_z': '3222.080000000', 'game_x': '1466.449951172', 'game_y': '0.099999994', 'game_z': '3004.080078125', 'angle_rad': '-0.256563405', 'sx': '1.434999994', 'sy': '1.052233934', 'sz': '1.156034426', 'threshold_x': '1467.951918182', 'threshold_z': '3009.805235596', 'outward_x': '0.253757950', 'outward_z': '0.967267751', 'shell_width': '23.878399904', 'shell_depth': '11.837792525', 'ground_storey_height': '3.778572058', 'upper_storey_height': '3.272447536', 'storeys': '3', 'door_width': '3.243099987', 'door_height': '2.885225448', 'door_local_x': '0.000000000', 'door_local_z': '5.918896262', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=391
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
