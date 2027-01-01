"""E09123 — Maison-atelier de sculpture de petites souris en bois ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E09123', 'entrance_id': '109123', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+11', 'plan_x': '-2082.000000000', 'plan_z': '3225.470000000', 'game_x': '752.000000000', 'game_y': '0.090119995', 'game_z': '3007.469970703', 'angle_rad': '-0.549255085', 'sx': '1.212777811', 'sy': '1.100076079', 'sz': '0.972413798', 'threshold_x': '754.599171143', 'threshold_z': '3011.716421814', 'outward_x': '0.522052026', 'outward_z': '0.852913643', 'shell_width': '20.180622780', 'shell_depth': '9.957517294', 'ground_storey_height': '3.950373201', 'upper_storey_height': '3.421236607', 'storeys': '3', 'door_width': '2.740877854', 'door_height': '3.016408610', 'door_local_x': '0.000000000', 'door_local_z': '4.978758647', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=269
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
