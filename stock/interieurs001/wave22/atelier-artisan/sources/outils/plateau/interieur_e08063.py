"""E08063 — Maison-atelier de remise en état des sangles de sac ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E08063', 'entrance_id': '108063', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+11', 'plan_x': '963.910000000', 'plan_z': '3055.170000000', 'game_x': '3797.909912109', 'game_y': '0.301319987', 'game_z': '2837.169921875', 'angle_rad': '3.029367988', 'sx': '1.392222224', 'sy': '1.014712930', 'sz': '0.984482752', 'threshold_x': '3797.345424500', 'threshold_z': '2832.161078186', 'outward_x': '-0.111989248', 'outward_z': '-0.993709419', 'shell_width': '23.166577803', 'shell_depth': '10.081103384', 'ground_storey_height': '3.791982218', 'upper_storey_height': '3.155757211', 'storeys': '3', 'door_width': '3.146422226', 'door_height': '2.782342853', 'door_local_x': '0.000000000', 'door_local_z': '5.040551692', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=243
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
