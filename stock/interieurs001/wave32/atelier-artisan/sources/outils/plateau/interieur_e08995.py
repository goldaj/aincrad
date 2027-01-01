"""E08995 — Maison-atelier de montage des petites broches à étoile stylisée ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E08995', 'entrance_id': '108995', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+11', 'plan_x': '855.480000000', 'plan_z': '3207.240000000', 'game_x': '3689.479980469', 'game_y': '0.109999999', 'game_z': '2989.239990234', 'angle_rad': '3.025702795', 'sx': '1.302777795', 'sy': '1.074139714', 'sz': '0.958620675', 'threshold_x': '3688.912449417', 'threshold_z': '2984.364774780', 'outward_x': '-0.115630624', 'outward_z': '-0.993292283', 'shell_width': '21.678222515', 'shell_depth': '9.816275713', 'ground_storey_height': '3.857235714', 'upper_storey_height': '3.340574511', 'storeys': '3', 'door_width': '2.944277818', 'door_height': '2.945291096', 'door_local_x': '0.000000000', 'door_local_z': '4.908137857', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=346
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
