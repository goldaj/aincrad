"""E06742 — Maison-atelier de tressage des rubans à double frange ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E06742', 'entrance_id': '106742', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+14_+10', 'plan_x': '845.570000000', 'plan_z': '2816.880000000', 'game_x': '3679.570068359', 'game_y': '0.599999964', 'game_z': '2598.879882812', 'angle_rad': '2.630909297', 'sx': '1.374999973', 'sy': '1.083240271', 'sz': '1.174999997', 'threshold_x': '3676.629606934', 'threshold_z': '2593.631459961', 'outward_x': '-0.488773529', 'outward_z': '-0.872410705', 'shell_width': '22.879999553', 'shell_depth': '12.031999971', 'ground_storey_height': '4.048068891', 'upper_storey_height': '3.368877242', 'storeys': '3', 'door_width': '3.107499939', 'door_height': '2.970244822', 'door_local_x': '0.000000000', 'door_local_z': '6.015999985', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=159
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
