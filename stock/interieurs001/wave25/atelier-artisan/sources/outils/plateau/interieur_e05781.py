"""E05781 — Maison-atelier de montage de petites patères triples ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E05781', 'entrance_id': '105781', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+09', 'plan_x': '-886.740000000', 'plan_z': '2659.800000000', 'game_x': '1947.260009766', 'game_y': '0.789999962', 'game_z': '2441.800048828', 'angle_rad': '-2.693915719', 'sx': '0.966111115', 'sy': '1.011838317', 'sz': '1.093103442', 'threshold_x': '1949.682663269', 'threshold_z': '2436.754884338', 'outward_x': '0.432872565', 'outward_z': '-0.901455125', 'shell_width': '16.076088961', 'shell_depth': '11.193379244', 'ground_storey_height': '3.633511396', 'upper_storey_height': '3.146817166', 'storeys': '3', 'door_width': '2.183411121', 'door_height': '2.774460665', 'door_local_x': '0.000000000', 'door_local_z': '5.596689622', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=91
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
