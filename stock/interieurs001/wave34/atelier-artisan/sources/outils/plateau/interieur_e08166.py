"""E08166 — Maison-atelier de préparation des petits pains à deux bosses ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E08166', 'entrance_id': '108166', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+11', 'plan_x': '1303.800000000', 'plan_z': '3072.510000000', 'game_x': '4137.799804688', 'game_y': '0.281960011', 'game_z': '2854.510009766', 'angle_rad': '-0.207519649', 'sx': '1.334444469', 'sy': '1.094397187', 'sz': '1.231896542', 'threshold_x': '4139.099321289', 'threshold_z': '2860.681996460', 'outward_x': '0.206033402', 'outward_z': '0.978544959', 'shell_width': '22.205155963', 'shell_depth': '12.614620589', 'ground_storey_height': '4.190446830', 'upper_storey_height': '3.403575252', 'storeys': '2', 'door_width': '3.015844500', 'door_height': '3.000837087', 'door_local_x': '0.000000000', 'door_local_z': '6.307310295', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=216
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
