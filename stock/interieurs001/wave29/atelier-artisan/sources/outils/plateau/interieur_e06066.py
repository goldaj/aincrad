"""E06066 — Maison-atelier de montage des supports de tasse à anse haute ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E06066', 'entrance_id': '106066', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+09', 'plan_x': '-1647.330000000', 'plan_z': '2705.670000000', 'game_x': '1186.670043945', 'game_y': '0.729999959', 'game_z': '2487.669921875', 'angle_rad': '-2.504547469', 'sx': '0.716111092', 'sy': '1.026594400', 'sz': '0.905172412', 'threshold_x': '1189.426739807', 'threshold_z': '2483.944461060', 'outward_x': '0.594822793', 'outward_z': '-0.803856856', 'shell_width': '11.916088572', 'shell_depth': '9.268965500', 'ground_storey_height': '3.930829959', 'upper_storey_height': '3.192708585', 'storeys': '2', 'door_width': '1.618411068', 'door_height': '2.814921846', 'door_local_x': '0.000000000', 'door_local_z': '4.634482750', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=107
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
