"""E06791 — Maison-atelier de bobines à croisillon et fil diagonal ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E06791', 'entrance_id': '106791', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+10', 'plan_x': '-1604.600000000', 'plan_z': '2825.460000000', 'game_x': '1229.400024414', 'game_y': '0.589999974', 'game_z': '2607.459960938', 'angle_rad': '-2.827956985', 'sx': '1.400555546', 'sy': '1.057011843', 'sz': '0.994827611', 'threshold_x': '1230.971471100', 'threshold_z': '2602.614914551', 'outward_x': '0.308518982', 'outward_z': '-0.951218186', 'shell_width': '23.305244281', 'shell_depth': '10.187034736', 'ground_storey_height': '3.950053256', 'upper_storey_height': '3.287306831', 'storeys': '3', 'door_width': '3.165255533', 'door_height': '2.898326473', 'door_local_x': '0.000000000', 'door_local_z': '5.093517368', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=122
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
