"""E05983 — Maison-atelier de plaques à relief en rayons croisés ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E05983', 'entrance_id': '105983', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+09', 'plan_x': '1189.070000000', 'plan_z': '2692.330000000', 'game_x': '4023.070068359', 'game_y': '0.752680004', 'game_z': '2474.330078125', 'angle_rad': '-0.123220242', 'sx': '1.269444452', 'sy': '1.070213079', 'sz': '1.155172456', 'threshold_x': '4023.797009583', 'threshold_z': '2480.199717407', 'outward_x': '0.122908665', 'outward_z': '0.992417987', 'shell_width': '21.123555689', 'shell_depth': '11.828965947', 'ground_storey_height': '4.097845881', 'upper_storey_height': '3.328362677', 'storeys': '2', 'door_width': '2.868944463', 'door_height': '2.934524264', 'door_local_x': '0.000000000', 'door_local_z': '5.914482974', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=110
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
