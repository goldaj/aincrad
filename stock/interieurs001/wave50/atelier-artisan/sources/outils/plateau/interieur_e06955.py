"""E06955 — Maison-atelier de tressage des rubans à nœud double en diagonale ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E06955', 'entrance_id': '106955', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+10', 'plan_x': '1990.810000000', 'plan_z': '2854.010000000', 'game_x': '4824.810058594', 'game_y': '0.555960000', 'game_z': '2636.010009766', 'angle_rad': '0.320442459', 'sx': '1.085555528', 'sy': '1.051155210', 'sz': '1.078448283', 'threshold_x': '4823.070811615', 'threshold_z': '2641.250591431', 'outward_x': '-0.314986528', 'outward_z': '0.949096142', 'shell_width': '18.063643989', 'shell_depth': '11.043310417', 'ground_storey_height': '3.774698357', 'upper_storey_height': '3.269092702', 'storeys': '3', 'door_width': '2.453355494', 'door_height': '2.882267585', 'door_local_x': '0.000000000', 'door_local_z': '5.521655208', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=189
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
