"""E05094 — Maison-atelier de tournage de petits pieds de meuble à bulbe ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E05094', 'entrance_id': '105094', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+09', 'plan_x': '-2011.490000000', 'plan_z': '2549.010000000', 'game_x': '822.510009766', 'game_y': '0.930000007', 'game_z': '2331.010009766', 'angle_rad': '-0.159348556', 'sx': '0.867777805', 'sy': '1.010019541', 'sz': '0.940517226', 'threshold_x': '823.274101257', 'threshold_z': '2335.764450378', 'outward_x': '0.158675050', 'outward_z': '0.987330861', 'shell_width': '14.439822678', 'shell_depth': '9.630896396', 'ground_storey_height': '3.626980171', 'upper_storey_height': '3.141160772', 'storeys': '3', 'door_width': '1.961177840', 'door_height': '2.769473581', 'door_local_x': '0.000000000', 'door_local_z': '4.815448198', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=61
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
