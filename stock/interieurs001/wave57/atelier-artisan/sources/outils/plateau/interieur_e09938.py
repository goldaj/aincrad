"""E09938 — Maison-atelier de maquettes de passerelles à deux supports de rive ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E09938', 'entrance_id': '109938', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+17_+12', 'plan_x': '1677.900000000', 'plan_z': '3345.180000000', 'game_x': '4511.899902344', 'game_y': '-0.058720000', 'game_z': '3127.179931641', 'angle_rad': '0.461116012', 'sx': '1.427777773', 'sy': '1.024513006', 'sz': '0.966379317', 'threshold_x': '4509.698361969', 'threshold_z': '3131.611021729', 'outward_x': '-0.444947835', 'outward_z': '0.895556488', 'shell_width': '23.758222136', 'shell_depth': '9.895724206', 'ground_storey_height': '3.922860301', 'upper_storey_height': '3.186235449', 'storeys': '2', 'door_width': '3.226777766', 'door_height': '2.809214663', 'door_local_x': '0.000000000', 'door_local_z': '4.947862103', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=363
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
