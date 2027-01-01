"""E06793 — Maison-atelier de bobines à filet et bouton haut ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E06793', 'entrance_id': '106793', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+10', 'plan_x': '894.170000000', 'plan_z': '2825.790000000', 'game_x': '3728.169921875', 'game_y': '0.588839948', 'game_z': '2607.790039062', 'angle_rad': '2.614154149', 'sx': '1.130555527', 'sy': '1.121249676', 'sz': '1.103448250', 'threshold_x': '3725.326328430', 'threshold_z': '2602.908176880', 'outward_x': '-0.503321609', 'outward_z': '-0.864099160', 'shell_width': '18.812443972', 'shell_depth': '11.299310076', 'ground_storey_height': '4.026407586', 'upper_storey_height': '3.487086492', 'storeys': '3', 'door_width': '2.555055491', 'door_height': '3.074466611', 'door_local_x': '0.000000000', 'door_local_z': '5.649655038', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=124
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
