"""E08350 — Maison-atelier de pochettes à double sangle verticale ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E08350', 'entrance_id': '108350', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+11', 'plan_x': '1938.280000000', 'plan_z': '3105.180000000', 'game_x': '4772.279785156', 'game_y': '0.241279989', 'game_z': '2887.179931641', 'angle_rad': '0.439473911', 'sx': '0.793333310', 'sy': '1.058309436', 'sz': '0.857758632', 'threshold_x': '4770.411267242', 'threshold_z': '2891.154335022', 'outward_x': '-0.425463426', 'outward_z': '0.904975620', 'shell_width': '13.201066281', 'shell_depth': '8.783448396', 'ground_storey_height': '4.052266830', 'upper_storey_height': '3.291342345', 'storeys': '2', 'door_width': '1.792933281', 'door_height': '2.901884473', 'door_local_x': '0.000000000', 'door_local_z': '4.391724198', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=250
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
