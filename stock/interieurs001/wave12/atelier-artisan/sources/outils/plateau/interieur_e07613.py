"""E07613 — Atelier des petites galettes à empreintes ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E07613', 'entrance_id': '107613', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+01_+10', 'plan_x': '-2510.170000000', 'plan_z': '2969.700000000', 'game_x': '323.829986572', 'game_y': '0.409999996', 'game_z': '2751.699951172', 'angle_rad': '-0.626224133', 'sx': '0.700000019', 'sy': '1.002314925', 'sz': '0.856896566', 'threshold_x': '326.401343384', 'threshold_z': '2755.254753113', 'outward_x': '0.586089561', 'outward_z': '0.810246275', 'shell_width': '11.648000318', 'shell_depth': '8.774620833', 'ground_storey_height': '4.040331463', 'upper_storey_height': '3.117199417', 'storeys': '2', 'door_width': '1.582000043', 'door_height': '2.748347525', 'door_local_x': '0.000000000', 'door_local_z': '4.387310417', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=245
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
