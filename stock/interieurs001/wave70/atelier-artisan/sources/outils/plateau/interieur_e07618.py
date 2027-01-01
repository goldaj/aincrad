"""E07618 — Maison-atelier de pains ovales à trois grains en diagonale ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E07618', 'entrance_id': '107618', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+10', 'plan_x': '-850.230000000', 'plan_z': '2970.600000000', 'game_x': '1983.770019531', 'game_y': '0.409999996', 'game_z': '2752.600097656', 'angle_rad': '0.425685793', 'sx': '1.292222239', 'sy': '1.083154202', 'sz': '0.937931009', 'threshold_x': '1981.786969910', 'threshold_z': '2756.973735046', 'outward_x': '-0.412945468', 'outward_z': '0.910755752', 'shell_width': '21.502578054', 'shell_depth': '9.604413532', 'ground_storey_height': '3.889606738', 'upper_storey_height': '3.368609567', 'storeys': '3', 'door_width': '2.920422260', 'door_height': '2.970008821', 'door_local_x': '0.000000000', 'door_local_z': '4.802206766', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=250
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
