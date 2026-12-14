"""Drive-time estimator for common Xinjiang tour routes."""
import sys
ROUTES = {
    ("urumqi","turpan"):(180,2.5),("urumqi","tianchi"):(110,1.5),
    ("urumqi","kanas"):(680,9.0),("kanas","hemu"):(70,1.5),
    ("urumqi","sayram"):(540,6.5),("yining","nalati"):(260,4.0),
    ("kashgar","karakul"):(190,3.5),("kashgar","tashkurgan"):(290,5.5),
}
def estimate(a,b,rest_every_h=2.0,rest_min=20):
    key=(a.lower(),b.lower())
    if key not in ROUTES: key=(key[1],key[0])
    if key not in ROUTES: raise KeyError(f"route not in table: {a}-{b}")
    km,hours=ROUTES[key]
    stops=int(hours//rest_every_h)
    total=hours+stops*rest_min/60
    return {"km":km,"drive_h":hours,"rest_stops":stops,"total_h":round(total,2)}
if __name__=="__main__":
    print(estimate(sys.argv[1],sys.argv[2]))
