"""E08543 — Maison-atelier de broches à trois perles en triangle ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E08543', 'entrance_id': '108543', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+11', 'plan_x': '1874.800000000', 'plan_z': '3137.520000000', 'game_x': '4708.799804688', 'game_y': '0.199999988', 'game_z': '2919.520019531', 'angle_rad': '0.432143540', 'sx': '0.951666666', 'sy': '0.978560686', 'sz': '1.112068951', 'threshold_x': '4706.415140381', 'threshold_z': '2924.690382690', 'outward_x': '-0.418818248', 'outward_z': '0.908070083', 'shell_width': '15.835733326', 'shell_depth': '11.387586057', 'ground_storey_height': '3.514011424', 'upper_storey_height': '3.043323734', 'storeys': '3', 'door_width': '2.150766666', 'door_height': '2.683213401', 'door_local_x': '0.000000000', 'door_local_z': '5.693793029', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=271
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
