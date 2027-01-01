"""E05607 — Maison-atelier de montage des petits porte-bougies à trois coupes ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E05607', 'entrance_id': '105607', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+17_+09', 'plan_x': '1657.830000000', 'plan_z': '2630.500000000', 'game_x': '4491.830078125', 'game_y': '0.829999983', 'game_z': '2412.500000000', 'angle_rad': '-2.831273111', 'sx': '0.718888873', 'sy': '1.014175177', 'sz': '0.884482740', 'threshold_x': '4493.212929993', 'threshold_z': '2408.187749939', 'outward_x': '0.305362932', 'outward_z': '-0.952236042', 'shell_width': '11.962310841', 'shell_depth': '9.057103262', 'ground_storey_height': '4.088140137', 'upper_storey_height': '3.154084799', 'storeys': '2', 'door_width': '1.624688852', 'door_height': '2.780868334', 'door_local_x': '0.000000000', 'door_local_z': '4.528551631', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=133
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
