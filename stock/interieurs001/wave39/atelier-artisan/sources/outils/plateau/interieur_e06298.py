"""E06298 — Maison-atelier de montage des petits porte-bougies à trois étages ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E06298', 'entrance_id': '106298', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+09', 'plan_x': '-1294.860000000', 'plan_z': '2744.330000000', 'game_x': '1539.140014648', 'game_y': '0.684679985', 'game_z': '2526.330078125', 'angle_rad': '0.396713365', 'sx': '1.169444408', 'sy': '1.099158406', 'sz': '1.250000015', 'threshold_x': '1536.667124786', 'threshold_z': '2532.233027954', 'outward_x': '-0.386389053', 'outward_z': '0.922335893', 'shell_width': '19.459554957', 'shell_depth': '12.800000149', 'ground_storey_height': '3.947077837', 'upper_storey_height': '3.418382643', 'storeys': '3', 'door_width': '2.642944363', 'door_height': '3.013892350', 'door_local_x': '0.000000000', 'door_local_z': '6.400000075', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=145
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
