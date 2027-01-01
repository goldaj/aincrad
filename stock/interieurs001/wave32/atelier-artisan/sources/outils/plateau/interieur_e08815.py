"""E08815 — Maison-atelier de sculpture de petits lapins assis en bois ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E08815', 'entrance_id': '108815', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+12_+11', 'plan_x': '349.560000000', 'plan_z': '3180.030000000', 'game_x': '3183.560058594', 'game_y': '0.149999991', 'game_z': '2962.030029297', 'angle_rad': '-2.919586766', 'sx': '1.157222219', 'sy': '1.028498054', 'sz': '1.261206920', 'threshold_x': '3184.981887817', 'threshold_z': '2955.731128540', 'outward_x': '0.220186724', 'outward_z': '-0.975457742', 'shell_width': '19.256177725', 'shell_depth': '12.914758857', 'ground_storey_height': '4.145875654', 'upper_storey_height': '3.198628947', 'storeys': '2', 'door_width': '2.615322215', 'door_height': '2.820141663', 'door_local_x': '0.000000000', 'door_local_z': '6.457379429', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=349
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
