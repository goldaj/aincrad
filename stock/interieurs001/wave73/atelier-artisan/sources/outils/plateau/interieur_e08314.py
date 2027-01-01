"""E08314 — Maison-atelier de pochettes à insert en arc et barrette ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E08314', 'entrance_id': '108314', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+11', 'plan_x': '-1941.340000000', 'plan_z': '3100.020000000', 'game_x': '892.659973145', 'game_y': '0.250000000', 'game_z': '2882.020019531', 'angle_rad': '-0.468620914', 'sx': '1.358333343', 'sy': '1.068191528', 'sz': '0.918103455', 'threshold_x': '894.783069153', 'threshold_z': '2886.213937378', 'outward_x': '0.451656306', 'outward_z': '0.892192009', 'shell_width': '22.602666831', 'shell_depth': '9.401379381', 'ground_storey_height': '3.835875778', 'upper_storey_height': '3.322075653', 'storeys': '3', 'door_width': '3.069833356', 'door_height': '2.928981171', 'door_local_x': '0.000000000', 'door_local_z': '4.700689690', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=311
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
