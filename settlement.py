"""Group-tour settlement calculator. All amounts in CNY."""
import argparse
def settle(revenue,hotel,tickets,meals,vehicle,guide,insurance,other=0):
    cost=hotel+tickets+meals+vehicle+guide+insurance+other
    return {"cost":cost,"profit":revenue-cost,"margin":round((revenue-cost)/revenue,4) if revenue else 0}
if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ["revenue","hotel","tickets","meals","vehicle","guide","insurance","other"]:
        p.add_argument("--"+k,type=float,default=0)
    a=p.parse_args(); print(settle(a.revenue,a.hotel,a.tickets,a.meals,a.vehicle,a.guide,a.insurance,a.other))
