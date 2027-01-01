"""E06768 — Maison-atelier de montage des petites navettes à fuseau ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E06768', 'entrance_id': '106768', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+10', 'plan_x': '1879.850000000', 'plan_z': '2821.240000000', 'game_x': '4713.850097656', 'game_y': '0.597039938', 'game_z': '2603.239990234', 'angle_rad': '0.215722677', 'sx': '1.206666712', 'sy': '1.014741421', 'sz': '1.251724084', 'threshold_x': '4712.478266144', 'threshold_z': '2609.500273437', 'outward_x': '-0.214053411', 'outward_z': '0.976821958', 'shell_width': '20.078934082', 'shell_depth': '12.817654619', 'ground_storey_height': '3.792088689', 'upper_storey_height': '3.155845819', 'storeys': '3', 'door_width': '2.727066768', 'door_height': '2.782420976', 'door_local_x': '0.000000000', 'door_local_z': '6.408827309', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=196
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
