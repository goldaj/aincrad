"""E08323 — Maison-atelier de petits gâteaux à trois grains en triangle ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E08323', 'entrance_id': '108323', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+11', 'plan_x': '2278.070000000', 'plan_z': '3101.960000000', 'game_x': '5112.069824219', 'game_y': '0.250000000', 'game_z': '2883.959960938', 'angle_rad': '-0.489913924', 'sx': '1.053333343', 'sy': '1.000255346', 'sz': '1.244827622', 'threshold_x': '5115.068882446', 'threshold_z': '2889.583782959', 'outward_x': '0.470549939', 'outward_z': '0.882373365', 'shell_width': '17.527466829', 'shell_depth': '12.747034852', 'ground_storey_height': '3.737954229', 'upper_storey_height': '3.110794127', 'storeys': '3', 'door_width': '2.380533355', 'door_height': '2.742700160', 'door_local_x': '0.000000000', 'door_local_z': '6.373517426', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=287
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
