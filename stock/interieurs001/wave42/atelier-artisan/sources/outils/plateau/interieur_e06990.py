"""E06990 — Maison-atelier de préparation des plis à rabat latéral ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E06990', 'entrance_id': '106990', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+10', 'plan_x': '2016.100000000', 'plan_z': '2860.810000000', 'game_x': '4850.100097656', 'game_y': '0.548759997', 'game_z': '2642.810058594', 'angle_rad': '-2.850820797', 'sx': '1.397777794', 'sy': '0.999602914', 'sz': '1.261206903', 'threshold_x': '4851.951375122', 'threshold_z': '2636.623741455', 'outward_x': '0.286691766', 'outward_z': '-0.958022876', 'shell_width': '23.259022498', 'shell_depth': '12.914758689', 'ground_storey_height': '3.589574064', 'upper_storey_height': '3.108765062', 'storeys': '3', 'door_width': '3.158977815', 'door_height': '2.740911190', 'door_local_x': '0.000000000', 'door_local_z': '6.457379344', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=149
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
