"""E08451 — Maison-atelier de montage des petites boîtes à lanière en croix ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E08451', 'entrance_id': '108451', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+11', 'plan_x': '-651.150000000', 'plan_z': '3123.180000000', 'game_x': '2182.850097656', 'game_y': '0.219280005', 'game_z': '2905.179931641', 'angle_rad': '-2.823419140', 'sx': '0.839444437', 'sy': '1.033900023', 'sz': '1.072413768', 'threshold_x': '2184.567784119', 'threshold_z': '2899.964763184', 'outward_x': '0.312832271', 'outward_z': '-0.949808386', 'shell_width': '13.968355427', 'shell_depth': '10.981516984', 'ground_storey_height': '4.167650991', 'upper_storey_height': '3.215429070', 'storeys': '2', 'door_width': '1.897144427', 'door_height': '2.834953862', 'door_local_x': '0.000000000', 'door_local_z': '5.490758492', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=265
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
