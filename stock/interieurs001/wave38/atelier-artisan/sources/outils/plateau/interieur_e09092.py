"""E09092 — Maison-atelier de montage de petites maquettes de toit à deux pans ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E09092', 'entrance_id': '109092', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+01_+11', 'plan_x': '-2395.570000000', 'plan_z': '3221.940000000', 'game_x': '438.429992676', 'game_y': '0.099999994', 'game_z': '3003.939941406', 'angle_rad': '0.315206479', 'sx': '1.119444427', 'sy': '1.123907685', 'sz': '0.961206911', 'threshold_x': '436.904302216', 'threshold_z': '3008.618856201', 'outward_x': '-0.310012784', 'outward_z': '0.950732388', 'shell_width': '18.627555265', 'shell_depth': '9.842758767', 'ground_storey_height': '4.035952498', 'upper_storey_height': '3.495352901', 'storeys': '3', 'door_width': '2.529944405', 'door_height': '3.081754873', 'door_local_x': '0.000000000', 'door_local_z': '4.921379384', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=357
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
