"""E08976 — Maison-atelier de petites housses à bordure en relief ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E08976', 'entrance_id': '108976', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+21_+11', 'plan_x': '2580.340000000', 'plan_z': '3204.450000000', 'game_x': '5414.339843750', 'game_y': '0.114199996', 'game_z': '2986.449951172', 'angle_rad': '-2.469989971', 'sx': '1.417222233', 'sy': '1.079854608', 'sz': '0.985344801', 'threshold_x': '5417.479030151', 'threshold_z': '2982.500624084', 'outward_x': '0.622241406', 'outward_z': '-0.782825416', 'shell_width': '23.582577963', 'shell_depth': '10.089930764', 'ground_storey_height': '4.134763292', 'upper_storey_height': '3.358347830', 'storeys': '2', 'door_width': '3.202922247', 'door_height': '2.960961334', 'door_local_x': '0.000000000', 'door_local_z': '5.044965382', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=283
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
