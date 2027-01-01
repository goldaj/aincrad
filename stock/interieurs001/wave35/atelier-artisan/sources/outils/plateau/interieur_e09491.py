"""E09491 — Maison-atelier de montage des petites trousses à bande ronde ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E09491', 'entrance_id': '109491', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+17_+11', 'plan_x': '1657.000000000', 'plan_z': '3277.310000000', 'game_x': '4491.000000000', 'game_y': '0.022760000', 'game_z': '3059.310058594', 'angle_rad': '-2.656042033', 'sx': '1.129999982', 'sy': '1.037661552', 'sz': '1.188793113', 'threshold_x': '4493.840597839', 'threshold_z': '3053.926940918', 'outward_x': '0.466695409', 'outward_z': '-0.884418111', 'shell_width': '18.803199704', 'shell_depth': '12.173241474', 'ground_storey_height': '3.877741221', 'upper_storey_height': '3.227127428', 'storeys': '3', 'door_width': '2.553799960', 'door_height': '2.845267977', 'door_local_x': '0.000000000', 'door_local_z': '6.086620737', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=313
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
