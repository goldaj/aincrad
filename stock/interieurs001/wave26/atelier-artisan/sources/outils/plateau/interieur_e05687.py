"""E05687 — Maison-atelier de glaçage des petits vases à col court ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E05687', 'entrance_id': '105687', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+09', 'plan_x': '1363.120000000', 'plan_z': '2644.750000000', 'game_x': '4197.120117188', 'game_y': '0.813000023', 'game_z': '2426.750000000', 'angle_rad': '3.011740152', 'sx': '0.903888874', 'sy': '1.027394414', 'sz': '1.158620717', 'threshold_x': '4196.351977234', 'threshold_z': '2420.867804565', 'outward_x': '-0.129487887', 'outward_z': '-0.991581004', 'shell_width': '15.040710864', 'shell_depth': '11.864276146', 'ground_storey_height': '3.933893211', 'upper_storey_height': '3.195196627', 'storeys': '2', 'door_width': '2.042788855', 'door_height': '2.817115483', 'door_local_x': '0.000000000', 'door_local_z': '5.932138073', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=127
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
