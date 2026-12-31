"""E06772 — Atelier des coffrets de petits dessins ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E06772', 'entrance_id': '106772', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+10', 'plan_x': '1159.710000000', 'plan_z': '2822.170000000', 'game_x': '3993.709960938', 'game_y': '0.593319952', 'game_z': '2604.169921875', 'angle_rad': '-0.144513259', 'sx': '0.942222196', 'sy': '0.947104275', 'sz': '0.883620672', 'threshold_x': '3994.361485596', 'threshold_z': '2608.646900635', 'outward_x': '0.144010779', 'outward_z': '0.989576119', 'shell_width': '15.678577344', 'shell_depth': '9.048275680', 'ground_storey_height': '3.817777333', 'upper_storey_height': '2.945494296', 'storeys': '2', 'door_width': '2.129422163', 'door_height': '2.596959923', 'door_local_x': '0.000000000', 'door_local_z': '4.524137840', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=211
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
