"""E06925 — Maison-atelier de montage des petites navettes à boucle de fil ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E06925', 'entrance_id': '106925', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+10', 'plan_x': '-2140.420000000', 'plan_z': '2848.790000000', 'game_x': '693.580017090', 'game_y': '0.560000002', 'game_z': '2630.790039062', 'angle_rad': '-3.102322747', 'sx': '1.023888923', 'sy': '1.004130244', 'sz': '0.982758618', 'threshold_x': '693.777561646', 'threshold_z': '2625.762194214', 'outward_x': '0.039259814', 'outward_z': '-0.999229036', 'shell_width': '17.037511676', 'shell_depth': '10.063448251', 'ground_storey_height': '3.844814705', 'upper_storey_height': '3.122845060', 'storeys': '2', 'door_width': '2.313988966', 'door_height': '2.753325130', 'door_local_x': '0.000000000', 'door_local_z': '5.031724125', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=148
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
