"""E06111 — Maison-atelier de bourses à cordon et nœud latéral ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E06111', 'entrance_id': '106111', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+09', 'plan_x': '-2190.890000000', 'plan_z': '2712.480000000', 'game_x': '643.109985352', 'game_y': '0.729999959', 'game_z': '2494.479980469', 'angle_rad': '0.327249234', 'sx': '1.334444414', 'sy': '1.010096550', 'sz': '1.181896510', 'threshold_x': '641.164855347', 'threshold_z': '2500.210148315', 'outward_x': '-0.321439464', 'outward_z': '0.946930130', 'shell_width': '22.205155043', 'shell_depth': '12.102620260', 'ground_storey_height': '3.867659690', 'upper_storey_height': '3.141400270', 'storeys': '2', 'door_width': '3.015844375', 'door_height': '2.769684740', 'door_local_x': '0.000000000', 'door_local_z': '6.051310130', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=99
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
