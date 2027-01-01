"""E06095 — Maison-atelier de glaçage de vases à lèvres hautes ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E06095', 'entrance_id': '106095', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+09', 'plan_x': '-816.730000000', 'plan_z': '2710.070000000', 'game_x': '2017.270019531', 'game_y': '0.729999959', 'game_z': '2492.070068359', 'angle_rad': '-2.738072526', 'sx': '1.349444439', 'sy': '1.041275859', 'sz': '1.020689633', 'threshold_x': '2019.322024078', 'threshold_z': '2487.263860779', 'outward_x': '0.392658175', 'outward_z': '-0.919684488', 'shell_width': '22.454755465', 'shell_depth': '10.451861838', 'ground_storey_height': '4.197382987', 'upper_storey_height': '3.238367921', 'storeys': '2', 'door_width': '3.049744432', 'door_height': '2.855178405', 'door_local_x': '0.000000000', 'door_local_z': '5.225930919', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=147
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
