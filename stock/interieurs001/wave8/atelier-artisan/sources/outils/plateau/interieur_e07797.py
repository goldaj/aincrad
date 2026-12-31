"""E07797 — Atelier des pages pliées ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E07797', 'entrance_id': '107797', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+10', 'plan_x': '1945.940000000', 'plan_z': '3003.950000000', 'game_x': '4779.939941406', 'game_y': '0.366200000', 'game_z': '2785.949951172', 'angle_rad': '-2.683269194', 'sx': '1.297222195', 'sy': '1.030890942', 'sz': '0.995689656', 'threshold_x': '4782.195496674', 'threshold_z': '2781.378149414', 'outward_x': '0.442445216', 'outward_z': '-0.896795535', 'shell_width': '21.585777326', 'shell_depth': '10.195862078', 'ground_storey_height': '3.947281415', 'upper_storey_height': '3.206070828', 'storeys': '2', 'door_width': '2.931722161', 'door_height': '2.826702962', 'door_local_x': '0.000000000', 'door_local_z': '5.097931039', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=169
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
