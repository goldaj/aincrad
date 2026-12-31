"""E09255 — Teintures des bruyères ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
import artisan_v1 as a
import interieurs_001_batch_tronc_v2 as tronc_v2

def _avec_tronc(fn,*args):
    prev=(a.T,a.coque_batch)
    a.T=tronc_v2;a.coque_batch=tronc_v2.coque_batch
    try:return fn(*args)
    finally:a.T,a.coque_batch=prev

def construire_candidat(*args):return _avec_tronc(a.construire_candidat,*args)
def run(*args):return _avec_tronc(a.run,*args)
ROW={'origin': 'E09255', 'entrance_id': '109255', 'model': 'Rue2', 'bank': 'ville', 'role_hint': 'Drap', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+11', 'plan_x': '578.620000000', 'plan_z': '3244.440000000', 'game_x': '3412.620117188', 'game_y': '0.064240001', 'game_z': '3026.439941406', 'angle_rad': '-2.920983041', 'sx': '0.642777804', 'sy': '1.188352346', 'sz': '1.204310361', 'threshold_x': '3413.969404144', 'threshold_z': '3020.423311768', 'outward_x': '0.218824502', 'outward_z': '-0.975764233', 'shell_width': '10.695822652', 'shell_depth': '12.332138095', 'ground_storey_height': '4.541882668', 'upper_storey_height': '3.695775797', 'storeys': '2', 'door_width': '1.194281159', 'door_height': '3.171712413', 'door_local_x': '0.000000000', 'door_local_z': '6.166069048', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=304
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
