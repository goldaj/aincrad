"""E08779 — Maison-atelier de sculpture des petits hérissons à dos hérissé ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E08779', 'entrance_id': '108779', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+11', 'plan_x': '-830.290000000', 'plan_z': '3174.120000000', 'game_x': '2003.709960938', 'game_y': '0.155519992', 'game_z': '2956.120117188', 'angle_rad': '-2.814168882', 'sx': '1.333888851', 'sy': '0.950608611', 'sz': '0.900000011', 'threshold_x': '2005.191915588', 'threshold_z': '2951.756921692', 'outward_x': '0.321604735', 'outward_z': '-0.946874012', 'shell_width': '22.195910477', 'shell_depth': '9.216000113', 'ground_storey_height': '3.413635522', 'upper_storey_height': '2.956392781', 'storeys': '3', 'door_width': '3.014588803', 'door_height': '2.606568812', 'door_local_x': '0.000000000', 'door_local_z': '4.608000056', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=302
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
