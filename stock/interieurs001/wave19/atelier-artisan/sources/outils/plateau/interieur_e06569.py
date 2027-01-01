"""E06569 — Atelier des petites jarres à décor de chevrons ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E06569', 'entrance_id': '106569', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+10', 'plan_x': '-2103.050000000', 'plan_z': '2788.510000000', 'game_x': '730.950012207', 'game_y': '0.629999995', 'game_z': '2570.510009766', 'angle_rad': '-0.181863311', 'sx': '0.992777759', 'sy': '0.941306472', 'sz': '0.835344843', 'threshold_x': '731.723554764', 'threshold_z': '2574.716441345', 'outward_x': '0.180862468', 'outward_z': '0.983508397', 'shell_width': '16.519821914', 'shell_depth': '8.553931195', 'ground_storey_height': '3.794406388', 'upper_storey_height': '2.927463127', 'storeys': '2', 'door_width': '2.243677736', 'door_height': '2.581062346', 'door_local_x': '0.000000000', 'door_local_z': '4.276965597', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=147
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
