"""E08862 — Maison-atelier de broches à trois petits croissants ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E08862', 'entrance_id': '108862', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+11', 'plan_x': '-884.110000000', 'plan_z': '3186.670000000', 'game_x': '1949.890014648', 'game_y': '0.140000001', 'game_z': '2968.669921875', 'angle_rad': '-2.640334096', 'sx': '1.193333298', 'sy': '0.932165504', 'sz': '1.209482798', 'threshold_x': '1952.865719299', 'threshold_z': '2963.239187012', 'outward_x': '0.480529647', 'outward_z': '-0.876978482', 'shell_width': '19.857066072', 'shell_depth': '12.385103847', 'ground_storey_height': '3.347406323', 'upper_storey_height': '2.899034716', 'storeys': '3', 'door_width': '2.696933253', 'door_height': '2.555997811', 'door_local_x': '0.000000000', 'door_local_z': '6.192551923', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=299
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
