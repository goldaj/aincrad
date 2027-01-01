"""E06713 — Maison-atelier de montage des petites navettes à fil croisé ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E06713', 'entrance_id': '106713', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+17_+10', 'plan_x': '1773.540000000', 'plan_z': '2811.530000000', 'game_x': '4607.540039062', 'game_y': '0.610000014', 'game_z': '2593.530029297', 'angle_rad': '0.311017675', 'sx': '1.279444399', 'sy': '1.166454315', 'sz': '1.020689631', 'threshold_x': '4605.940759735', 'threshold_z': '2598.505233765', 'outward_x': '-0.306027644', 'outward_z': '0.952022626', 'shell_width': '21.289954795', 'shell_depth': '10.451861818', 'ground_storey_height': '4.188737446', 'upper_storey_height': '3.627672920', 'storeys': '3', 'door_width': '2.891544341', 'door_height': '3.198417732', 'door_local_x': '0.000000000', 'door_local_z': '5.225930909', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=130
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
