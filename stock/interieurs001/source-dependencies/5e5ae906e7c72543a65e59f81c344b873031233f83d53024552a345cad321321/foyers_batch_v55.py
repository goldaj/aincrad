"""V55 role adapter + supported wall textiles, thin rugs, bare seat accessories."""
from foyers_batch_v8 import construire as build,export_one
from foyers_roles_v55 import role,add_hero,fingerprint
from foyers_walltextiles_v24 import decorate_textiles
from foyers_rugs_v15 import decorate_rugs
from foyers_seat_detail_v17 import decorate_seats
from foyers_lamp_support_v28 import decorate_lamp_support
def repair_effective_seed(meta,seed):
 # V8 shadows its numeric v with placement data. Keep arithmetic from the
 # exact deterministic retry rule; repair only prospective display metadata.
 attempt=meta['attempt']
 if type(seed) is not int or type(attempt) is not int or not 0<=attempt<5:raise ValueError('invalid deterministic attempt metadata')
 meta['effective_seed']=seed+attempt*1543
def construire(profile,role_index,seed,max_attempts=5):
 d=build(profile,role_index,seed,max_attempts,role_resolver=role,hero_placer=add_hero,fingerprinter=fingerprint);r=role(role_index)
 repair_effective_seed(d._production_meta,seed)
 d._production_meta['wall_textiles']=decorate_textiles(d,r,seed);d._production_meta['private_rugs']=decorate_rugs(d,r,seed);seats=decorate_seats(d,r,seed);d._production_meta['seat_accessories']=seats;d._production_meta['occupancy_details'].extend(seats);d._production_meta['lamp_supports_v28']=decorate_lamp_support(d);d.verifier();return d
