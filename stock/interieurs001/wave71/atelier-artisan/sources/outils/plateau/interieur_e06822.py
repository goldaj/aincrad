"""E06822 — Maison-atelier de cadres à tissage à deux bandes en N ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E06822', 'entrance_id': '106822', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+14_+10', 'plan_x': '936.080000000', 'plan_z': '2830.000000000', 'game_x': '3770.080078125', 'game_y': '0.579999983', 'game_z': '2612.000000000', 'angle_rad': '-0.121474919', 'sx': '1.239444395', 'sy': '1.096132636', 'sz': '0.912068988', 'threshold_x': '3770.645946770', 'threshold_z': '2616.635381470', 'outward_x': '0.121176389', 'outward_z': '0.992630990', 'shell_width': '20.624354730', 'shell_depth': '9.339586435', 'ground_storey_height': '3.936212296', 'upper_storey_height': '3.408972498', 'storeys': '3', 'door_width': '2.801144332', 'door_height': '3.005595688', 'door_local_x': '0.000000000', 'door_local_z': '4.669793217', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=142
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
