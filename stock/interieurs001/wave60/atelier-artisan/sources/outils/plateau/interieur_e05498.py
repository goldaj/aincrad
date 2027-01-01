"""E05498 — Maison-atelier de tournage de pieds de tabouret à gorge spiralée ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E05498', 'entrance_id': '105498', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+09', 'plan_x': '-2157.680000000', 'plan_z': '2613.260000000', 'game_x': '676.320007324', 'game_y': '0.849999964', 'game_z': '2395.260009766', 'angle_rad': '0.667762965', 'sx': '1.031666634', 'sy': '1.038881063', 'sz': '1.246551703', 'threshold_x': '672.367861633', 'threshold_z': '2400.271483459', 'outward_x': '-0.619230998', 'outward_z': '0.785208871', 'shell_width': '17.166932797', 'shell_depth': '12.764689443', 'ground_storey_height': '3.882298534', 'upper_storey_height': '3.230920107', 'storeys': '3', 'door_width': '2.331566594', 'door_height': '2.848611876', 'door_local_x': '0.000000000', 'door_local_z': '6.382344722', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=88
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
