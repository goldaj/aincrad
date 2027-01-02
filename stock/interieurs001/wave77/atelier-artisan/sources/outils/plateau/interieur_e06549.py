"""E06549 — Maison-atelier de dessous de plats à trois appuis et décor triangulaire ; invention non canonique, recette métier v77."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v77 import construire_candidat,run
ROW={'origin': 'E06549', 'entrance_id': '106549', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+10', 'plan_x': '1494.780000000', 'plan_z': '2785.750000000', 'game_x': '4328.779785156', 'game_y': '0.629999995', 'game_z': '2567.750000000', 'angle_rad': '-0.274191232', 'sx': '1.136111079', 'sy': '1.137059927', 'sz': '1.168103414', 'threshold_x': '4330.399167328', 'threshold_z': '2573.507277832', 'outward_x': '0.270768470', 'outward_z': '0.962644501', 'shell_width': '18.904888363', 'shell_depth': '11.961378959', 'ground_storey_height': '4.083182198', 'upper_storey_height': '3.536256373', 'storeys': '3', 'door_width': '2.567611040', 'door_height': '3.117818320', 'door_local_x': '0.000000000', 'door_local_z': '5.980689480', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=94
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
