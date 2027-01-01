"""E05788 — Maison-atelier de montage de dessous-de-plat à trois boucles en triangle ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E05788', 'entrance_id': '105788', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+09', 'plan_x': '724.230000000', 'plan_z': '2661.180000000', 'game_x': '3558.229980469', 'game_y': '0.789999962', 'game_z': '2443.179931641', 'angle_rad': '2.587625160', 'sx': '1.247777795', 'sy': '1.044214010', 'sz': '1.060344852', 'threshold_x': '3555.373988953', 'threshold_z': '2438.562900085', 'outward_x': '-0.526065492', 'outward_z': '-0.850444059', 'shell_width': '20.763022517', 'shell_depth': '10.857931280', 'ground_storey_height': '3.998295445', 'upper_storey_height': '3.247505572', 'storeys': '2', 'door_width': '2.819977818', 'door_height': '2.863234816', 'door_local_x': '0.000000000', 'door_local_z': '5.428965640', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=109
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
