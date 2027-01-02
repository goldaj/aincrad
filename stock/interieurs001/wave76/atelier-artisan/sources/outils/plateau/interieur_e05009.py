"""E05009 — Maison-atelier de tabourets bas à trois pieds divergents et assise ronde ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E05009', 'entrance_id': '105009', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+09', 'plan_x': '847.290000000', 'plan_z': '2536.120000000', 'game_x': '3681.290039062', 'game_y': '0.939999998', 'game_z': '2318.120117188', 'angle_rad': '-0.542448354', 'sx': '1.184999994', 'sy': '1.140753388', 'sz': '0.943103467', 'threshold_x': '3683.782774811', 'threshold_z': '2322.255635681', 'outward_x': '0.516234423', 'outward_z': '0.856447325', 'shell_width': '19.718399893', 'shell_depth': '9.657379504', 'ground_storey_height': '4.096445418', 'upper_storey_height': '3.547743038', 'storeys': '3', 'door_width': '2.678099985', 'door_height': '3.127945791', 'door_local_x': '0.000000000', 'door_local_z': '4.828689752', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=62
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
