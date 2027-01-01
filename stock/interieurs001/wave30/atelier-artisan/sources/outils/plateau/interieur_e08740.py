"""E08740 — Maison-atelier de présentation des petits plateaux de biscuits et fruits ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E08740', 'entrance_id': '108740', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+11', 'plan_x': '652.670000000', 'plan_z': '3168.080000000', 'game_x': '3486.669921875', 'game_y': '0.159999996', 'game_z': '2950.080078125', 'angle_rad': '2.926044500', 'sx': '1.107777822', 'sy': '1.155283570', 'sz': '1.200000041', 'threshold_x': '3485.355825043', 'threshold_z': '2944.078254395', 'outward_x': '-0.213882930', 'outward_z': '-0.976859300', 'shell_width': '18.433422964', 'shell_depth': '12.288000419', 'ground_storey_height': '4.148623301', 'upper_storey_height': '3.592931904', 'storeys': '3', 'door_width': '2.503577879', 'door_height': '3.167787550', 'door_local_x': '0.000000000', 'door_local_z': '6.144000210', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=230
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
