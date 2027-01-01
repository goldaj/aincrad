"""E07211 — Maison-atelier de cadres à tissage à deux bandes courbes ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E07211', 'entrance_id': '107211', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+10', 'plan_x': '919.700000000', 'plan_z': '2900.000000000', 'game_x': '3753.699951172', 'game_y': '0.500000000', 'game_z': '2682.000000000', 'angle_rad': '2.662499738', 'sx': '1.278333304', 'sy': '1.119644046', 'sz': '1.234482806', 'threshold_x': '3750.786338806', 'threshold_z': '2676.391057129', 'outward_x': '-0.460974407', 'outward_z': '-0.887413430', 'shell_width': '21.271466185', 'shell_depth': '12.641103931', 'ground_storey_height': '4.020641769', 'upper_storey_height': '3.482092983', 'storeys': '3', 'door_width': '2.889033268', 'door_height': '3.070063974', 'door_local_x': '0.000000000', 'door_local_z': '6.320551966', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=143
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
