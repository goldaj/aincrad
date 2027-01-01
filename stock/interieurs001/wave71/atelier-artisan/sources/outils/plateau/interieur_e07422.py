"""E07422 — Maison-atelier de porte-registres à deux jambes en arc ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E07422', 'entrance_id': '107422', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+17_+10', 'plan_x': '1663.050000000', 'plan_z': '2935.690000000', 'game_x': '4497.049804688', 'game_y': '0.449999988', 'game_z': '2717.689941406', 'angle_rad': '2.884331129', 'sx': '0.774444439', 'sy': '1.063480973', 'sz': '0.864655189', 'threshold_x': '4495.923420334', 'threshold_z': '2713.408598938', 'outward_x': '-0.254433156', 'outward_z': '-0.967090362', 'shell_width': '12.886755465', 'shell_depth': '8.854069131', 'ground_storey_height': '3.974228397', 'upper_storey_height': '3.307425827', 'storeys': '3', 'door_width': '1.750244432', 'door_height': '2.916064829', 'door_local_x': '0.000000000', 'door_local_z': '4.427034565', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=204
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
