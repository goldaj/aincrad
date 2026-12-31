"""E05308 — Atelier des petites caisses de rangement ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E05308', 'entrance_id': '105308', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+09', 'plan_x': '-2135.500000000', 'plan_z': '2583.600000000', 'game_x': '698.500000000', 'game_y': '0.887600005', 'game_z': '2365.600097656', 'angle_rad': '0.693942921', 'sx': '1.230555554', 'sy': '1.060580492', 'sz': '1.262931048', 'threshold_x': '694.364387512', 'threshold_z': '2370.570866394', 'outward_x': '-0.639573188', 'outward_z': '0.768730211', 'shell_width': '20.476444423', 'shell_depth': '12.932413927', 'ground_storey_height': '4.060962704', 'upper_storey_height': '3.298405330', 'storeys': '2', 'door_width': '2.781055553', 'door_height': '2.908111709', 'door_local_x': '0.000000000', 'door_local_z': '6.466206963', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=81
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
