"""E07177 — Étal de fruits confits ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E07177', 'entrance_id': '107177', 'model': 'Rue5', 'bank': 'ville', 'role_hint': 'Fruit', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+10', 'plan_x': '-885.220000000', 'plan_z': '2894.700000000', 'game_x': '1948.780029297', 'game_y': '0.503199995', 'game_z': '2676.699951172', 'angle_rad': '-2.740865044', 'sx': '1.347222184', 'sy': '1.061240673', 'sz': '1.259482741', 'threshold_x': '1951.295534515', 'threshold_z': '2670.762270508', 'outward_x': '0.390088412', 'outward_z': '-0.920777406', 'shell_width': '22.417777147', 'shell_depth': '12.897103267', 'ground_storey_height': '4.182349493', 'upper_storey_height': '3.300458493', 'storeys': '2', 'door_width': '2.503138818', 'door_height': '2.832451356', 'door_local_x': '0.000000000', 'door_local_z': '6.448551634', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=206
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
