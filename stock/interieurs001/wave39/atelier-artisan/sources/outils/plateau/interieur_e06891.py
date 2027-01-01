"""E06891 — Maison-atelier de montage des petites bobines à double socle ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E06891', 'entrance_id': '106891', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+10', 'plan_x': '-782.180000000', 'plan_z': '2843.450000000', 'game_x': '2051.820068359', 'game_y': '0.568199992', 'game_z': '2625.449951172', 'angle_rad': '0.439299372', 'sx': '0.977222198', 'sy': '0.998202920', 'sz': '1.087068951', 'threshold_x': '2049.452906189', 'threshold_z': '2630.487271423', 'outward_x': '-0.425305467', 'outward_z': '0.905049866', 'shell_width': '16.260977371', 'shell_depth': '11.131586061', 'ground_storey_height': '3.584546686', 'upper_storey_height': '3.104411081', 'storeys': '3', 'door_width': '2.208522167', 'door_height': '2.737072407', 'door_local_x': '0.000000000', 'door_local_z': '5.565793030', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=125
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
