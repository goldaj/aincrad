"""E05387 — Maison-atelier du menuisier de petites caisses de rangement ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E05387', 'entrance_id': '105387', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+09', 'plan_x': '-2254.270000000', 'plan_z': '2595.480000000', 'game_x': '579.729980469', 'game_y': '0.870079994', 'game_z': '2377.479980469', 'angle_rad': '0.394095353', 'sx': '1.419999971', 'sy': '1.020365119', 'sz': '1.093103449', 'threshold_x': '577.581002502', 'threshold_z': '2382.647651978', 'outward_x': '-0.383973046', 'outward_z': '0.923344302', 'shell_width': '23.628799512', 'shell_depth': '11.193379315', 'ground_storey_height': '4.113091795', 'upper_storey_height': '3.173335520', 'storeys': '2', 'door_width': '3.209199934', 'door_height': '2.797841156', 'door_local_x': '0.000000000', 'door_local_z': '5.596689658', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=74
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
