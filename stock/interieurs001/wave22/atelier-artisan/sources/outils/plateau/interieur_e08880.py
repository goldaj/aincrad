"""E08880 — Maison-atelier des étuis de petit matériel de voyage ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E08880', 'entrance_id': '108880', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+11', 'plan_x': '1067.190000000', 'plan_z': '3189.860000000', 'game_x': '3901.189941406', 'game_y': '0.140000001', 'game_z': '2971.860107422', 'angle_rad': '2.595828225', 'sx': '1.300555573', 'sy': '1.031804323', 'sz': '1.066379317', 'threshold_x': '3898.355881958', 'threshold_z': '2967.193395386', 'outward_x': '-0.519071623', 'outward_z': '-0.854730747', 'shell_width': '21.641244733', 'shell_depth': '10.919724206', 'ground_storey_height': '4.159203227', 'upper_storey_height': '3.208911445', 'storeys': '2', 'door_width': '2.939255595', 'door_height': '2.829207454', 'door_local_x': '0.000000000', 'door_local_z': '5.459862103', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=295
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
