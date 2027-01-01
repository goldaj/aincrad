"""E08198 — Maison-atelier de montage des supports de plantes à potence en bois ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E08198', 'entrance_id': '108198', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+11', 'plan_x': '2057.590000000', 'plan_z': '3079.560000000', 'game_x': '4891.589843750', 'game_y': '0.269999981', 'game_z': '2861.560058594', 'angle_rad': '-2.721666417', 'sx': '1.429444451', 'sy': '0.953379512', 'sz': '1.135344882', 'threshold_x': '4893.959749603', 'threshold_z': '2856.252128906', 'outward_x': '0.407693100', 'outward_z': '-0.913119015', 'shell_width': '23.785955663', 'shell_depth': '11.625931588', 'ground_storey_height': '3.423585827', 'upper_storey_height': '2.965010282', 'storeys': '3', 'door_width': '3.230544459', 'door_height': '2.614166621', 'door_local_x': '0.000000000', 'door_local_z': '5.812965794', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=215
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
