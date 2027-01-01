"""E06089 — Maison-atelier de plaques en relief à deux branches et trois glands ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E06089', 'entrance_id': '106089', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+09', 'plan_x': '-2320.620000000', 'plan_z': '2709.680000000', 'game_x': '513.380004883', 'game_y': '0.729999959', 'game_z': '2491.679931641', 'angle_rad': '0.284663189', 'sx': '1.319444478', 'sy': '0.995273352', 'sz': '1.265517274', 'threshold_x': '511.560354004', 'threshold_z': '2497.898623047', 'outward_x': '-0.280834211', 'outward_z': '0.959756295', 'shell_width': '21.955556106', 'shell_depth': '12.958896886', 'ground_storey_height': '3.574026606', 'upper_storey_height': '3.095300124', 'storeys': '3', 'door_width': '2.981944519', 'door_height': '2.729039530', 'door_local_x': '0.000000000', 'door_local_z': '6.479448443', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=119
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
