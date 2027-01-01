"""E05875 — Maison-atelier de porte-bougies à trois barres courbes ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E05875', 'entrance_id': '105875', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+09', 'plan_x': '528.260000000', 'plan_z': '2675.770000000', 'game_x': '3362.260009766', 'game_y': '0.769999981', 'game_z': '2457.770019531', 'angle_rad': '0.738274260', 'sx': '1.419999990', 'sy': '1.055633187', 'sz': '1.231896559', 'threshold_x': '3358.015111084', 'threshold_z': '2462.435102539', 'outward_x': '-0.673012503', 'outward_z': '0.739631104', 'shell_width': '23.628799826', 'shell_depth': '12.614620769', 'ground_storey_height': '3.944901221', 'upper_storey_height': '3.283019212', 'storeys': '3', 'door_width': '3.209199976', 'door_height': '2.894546200', 'door_local_x': '0.000000000', 'door_local_z': '6.307310385', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=110
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
