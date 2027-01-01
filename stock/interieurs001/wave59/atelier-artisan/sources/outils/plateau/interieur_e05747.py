"""E05747 — Maison-atelier de pots à épaule à gradins et goulot étroit ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E05747', 'entrance_id': '105747', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+04_+09', 'plan_x': '-1611.650000000', 'plan_z': '2653.790000000', 'game_x': '1222.349975586', 'game_y': '0.799999952', 'game_z': '2435.790039062', 'angle_rad': '0.600044180', 'sx': '0.722222232', 'sy': '1.068828464', 'sz': '0.893103458', 'threshold_x': '1219.767873840', 'threshold_z': '2439.563928528', 'outward_x': '-0.564678936', 'outward_z': '0.825310668', 'shell_width': '12.017777944', 'shell_depth': '9.145379406', 'ground_storey_height': '3.838163013', 'upper_storey_height': '3.324056522', 'storeys': '3', 'door_width': '1.632222245', 'door_height': '2.930727647', 'door_local_x': '0.000000000', 'door_local_z': '4.572689703', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=90
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
