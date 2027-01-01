"""E08910 — Maison-atelier de maquettes de pavillons à poutres entrecroisées ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E08910', 'entrance_id': '108910', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+11', 'plan_x': '1345.010000000', 'plan_z': '3193.610000000', 'game_x': '4179.009765625', 'game_y': '0.129999995', 'game_z': '2975.610107422', 'angle_rad': '2.917143303', 'sx': '1.008333321', 'sy': '1.114337444', 'sz': '1.213793138', 'threshold_x': '4177.626580353', 'threshold_z': '2969.551369019', 'outward_x': '-0.222569559', 'outward_z': '-0.974916813', 'shell_width': '16.778666467', 'shell_depth': '12.429241737', 'ground_storey_height': '4.001585763', 'upper_storey_height': '3.465589452', 'storeys': '3', 'door_width': '2.278833306', 'door_height': '3.055513272', 'door_local_x': '0.000000000', 'door_local_z': '6.214620868', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=358
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
