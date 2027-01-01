"""E08110 — Maison-atelier de préparation des pots à feuilles dentelées ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E08110', 'entrance_id': '108110', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+11', 'plan_x': '-2192.170000000', 'plan_z': '3063.120000000', 'game_x': '641.830017090', 'game_y': '0.299519986', 'game_z': '2845.120117188', 'angle_rad': '3.089756375', 'sx': '1.054444435', 'sy': '1.015953779', 'sz': '0.935344823', 'threshold_x': '641.581886101', 'threshold_z': '2840.337584229', 'outward_x': '-0.051813068', 'outward_z': '-0.998656801', 'shell_width': '17.545955407', 'shell_depth': '9.577930986', 'ground_storey_height': '3.890087021', 'upper_storey_height': '3.159616253', 'storeys': '2', 'door_width': '2.383044424', 'door_height': '2.785745263', 'door_local_x': '0.000000000', 'door_local_z': '4.788965493', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=235
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
