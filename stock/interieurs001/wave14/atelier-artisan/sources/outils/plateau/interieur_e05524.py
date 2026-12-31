"""E05524 — Atelier des supports de cartes de visite ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E05524', 'entrance_id': '105524', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+09', 'plan_x': '1607.840000000', 'plan_z': '2617.390000000', 'game_x': '4441.839843750', 'game_y': '0.842439950', 'game_z': '2399.389892578', 'angle_rad': '-2.858500235', 'sx': '1.184999981', 'sy': '1.082715154', 'sz': '1.195689626', 'threshold_x': '4443.549860077', 'threshold_z': '2393.511637573', 'outward_x': '0.279326308', 'outward_z': '-0.960196237', 'shell_width': '19.718399677', 'shell_depth': '12.243861767', 'ground_storey_height': '4.145716323', 'upper_storey_height': '3.367244128', 'storeys': '2', 'door_width': '2.678099956', 'door_height': '2.968804951', 'door_local_x': '0.000000000', 'door_local_z': '6.121930883', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=114
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
