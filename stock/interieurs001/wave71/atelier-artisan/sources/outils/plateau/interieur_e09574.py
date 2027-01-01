"""E09574 — Maison-atelier de maquettes de pontons à deux piliers et trois poutres ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E09574', 'entrance_id': '109574', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+11', 'plan_x': '-2277.210000000', 'plan_z': '3288.480000000', 'game_x': '556.789978027', 'game_y': '0.010000000', 'game_z': '3070.479980469', 'angle_rad': '0.362330361', 'sx': '1.436111158', 'sy': '1.019749641', 'sz': '1.078448239', 'threshold_x': '554.832803955', 'threshold_z': '3075.643132935', 'outward_x': '-0.354454252', 'outward_z': '0.935073357', 'shell_width': '23.896889671', 'shell_depth': '11.043309963', 'ground_storey_height': '3.661920962', 'upper_storey_height': '3.171421385', 'storeys': '3', 'door_width': '3.245611217', 'door_height': '2.796153517', 'door_local_x': '0.000000000', 'door_local_z': '5.521654981', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=387
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
