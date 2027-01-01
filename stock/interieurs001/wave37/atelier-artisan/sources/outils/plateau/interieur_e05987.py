"""E05987 — Maison-atelier de glaçage de vases à lèvres moulurées ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E05987', 'entrance_id': '105987', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+09', 'plan_x': '-2077.700000000', 'plan_z': '2692.610000000', 'game_x': '756.299987793', 'game_y': '0.751559973', 'game_z': '2474.610107422', 'angle_rad': '-0.263719248', 'sx': '0.987222230', 'sy': '0.980261803', 'sz': '1.227586176', 'threshold_x': '757.938380585', 'threshold_z': '2480.678049927', 'outward_x': '0.260673009', 'outward_z': '0.965427150', 'shell_width': '16.427377915', 'shell_depth': '12.570482438', 'ground_storey_height': '3.951435327', 'upper_storey_height': '3.048614206', 'storeys': '2', 'door_width': '2.231122241', 'door_height': '2.687877863', 'door_local_x': '0.000000000', 'door_local_z': '6.285241219', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=136
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
