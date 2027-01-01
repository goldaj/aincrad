"""E05096 — Maison-atelier de montage de petits escabeaux à étage décalé ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E05096', 'entrance_id': '105096', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+09', 'plan_x': '824.060000000', 'plan_z': '2549.120000000', 'game_x': '3658.060058594', 'game_y': '0.930000007', 'game_z': '2331.120117188', 'angle_rad': '2.627418662', 'sx': '1.401111079', 'sy': '1.035715818', 'sz': '1.100000019', 'threshold_x': '3655.290151978', 'threshold_z': '2326.216338806', 'outward_x': '-0.491815812', 'outward_z': '-0.870699263', 'shell_width': '23.314488357', 'shell_depth': '11.264000191', 'ground_storey_height': '3.870470013', 'upper_storey_height': '3.221076195', 'storeys': '3', 'door_width': '3.166511039', 'door_height': '2.839932774', 'door_local_x': '0.000000000', 'door_local_z': '5.632000096', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=52
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
