"""
Carware BIA (slide 20) - hourly simulation of ONE disruption.

Every rule comes from the case (Story_Carware_cyber_2026.pdf) unless marked ASSUMPTION.
Run:  python3 bia_sim.py           -> prints the slide-20 table
"""
from collections import deque

# ---- case data -------------------------------------------------------------
REV_H = 50_000            # EUR of orders per hour (case p.9, flat, 24/7 operation p.4)
SHARE = {"contract": 0.50, "offline": 0.25, "online": 0.25}   # p.6-7
STOCK_INT = 72            # internal parts: current level 3 days (p.5)
STOCK_INT_MAX = 144       # internal parts storage capacity 6 days (p.5)
STOCK_EXT = 72            # external parts: 3 days (p.5)
SURGE = 1.2               # manufacturing and assembly up to +20 % (p.14)
SURGE_COST = 1_000        # EUR per hour of surge, for manufacturing and for assembly (p.15)
CANCEL_H = 72             # online/offline orders cancelled if not shipped within 3 days (p.6-7)
PENALTY = [(240, 0.80), (120, 0.50), (48, 0.20)]   # delay > 10/5/2 days -> % of order value (p.6)
# ASSUMPTION: raw material (5 days of stock) and external parts are replenished by suppliers and
# inbound logistics, which are not disrupted in these scenarios -> never binding.
# ASSUMPTION: delay = actual shipping hour - order hour (in normal operation orders ship in the same step).
# ASSUMPTION: penalty brackets are not cumulative (the delay of the order sets one rate).


def penalty_rate(delay):
    for lim, rate in PENALTY:
        if delay > lim:
            return rate
    return 0.0


ORDER60 = SHARE["contract"] * REV_H * 24 * 60   # value of a 60-day contractual production order (36 MEUR)


def simulate(hours, man_down=False, asm_down=False, web_down=False, trace=False, penalty_mode="delivery"):
    """Disruption from hour 0 to hour `hours`. Returns losses in EUR.
    penalty_mode="delivery": penalty = % of the value of each LATE delivery (main reading)
    penalty_mode="order60" : penalty = % of the whole 60-day contractual order, set by the worst delay
                             (alternative reading of "% of the order value", sensitivity only)"""
    max_delay = 0
    q_con, q_oth = deque(), deque()      # queues of [hour, qty] (qty in hours of total demand)
    I = STOCK_INT
    loss = dict(nondelivery=0.0, missed_online=0.0, penalties=0.0, recovery_man=0.0, recovery_asm=0.0)
    log = []
    t, idle = 0, 0
    while True:
        down = t < hours
        # 1) new orders
        q_con.append([t, SHARE["contract"]])
        q_oth.append([t, SHARE["offline"]])
        if down and web_down:
            loss["missed_online"] += SHARE["online"] * REV_H        # cannot be placed, never recovered
        else:
            q_oth.append([t, SHARE["online"]])
        # 2) cancel online/offline orders older than 3 days
        while q_oth and t - q_oth[0][0] > CANCEL_H:
            loss["nondelivery"] += q_oth.popleft()[1] * REV_H
        # 3) assembly (ATO: assembled = shipped). Priority to contractual backlog (p.14).
        backlog = sum(x[1] for x in q_con) + sum(x[1] for x in q_oth)
        a_cap = 0.0 if (down and asm_down) else (SURGE if backlog > 1 + 1e-9 else 1.0)
        a_cap = min(a_cap, I)                        # needs internal parts (external parts not binding)
        out = a_cap
        for q, is_con in ((q_con, True), (q_oth, False)):
            while out > 1e-12 and q:
                h, qty = q[0]
                take = min(qty, out)
                if is_con:
                    max_delay = max(max_delay, t - h)
                    if penalty_mode == "delivery":
                        loss["penalties"] += take * REV_H * penalty_rate(t - h)
                q[0][1] -= take; out -= take
                if q[0][1] <= 1e-12: q.popleft()
        used = a_cap - out
        if used > 1 + 1e-9: loss["recovery_asm"] += SURGE_COST
        I -= used
        # 4) manufacturing refills the internal parts stock
        if down and man_down:
            p = 0.0
        elif down and asm_down:
            p = min(1.0, STOCK_INT_MAX - I)          # keeps producing into the spare storage (p.5)
        else:
            p = max(0.0, min(SURGE, STOCK_INT - I, STOCK_INT_MAX - I))   # back to the 3-day default level
        if p > 1 + 1e-9: loss["recovery_man"] += SURGE_COST
        I += p
        if trace: log.append((t, round(I, 2), round(sum(x[1] for x in q_con), 2), round(sum(x[1] for x in q_oth), 2), round(used, 2), round(p, 2)))
        # stop when everything is back to normal
        normal = (not down) and not q_con and len(q_oth) <= 2 and I >= STOCK_INT - 1e-9 and backlog <= 1 + 1e-9
        idle = idle + 1 if normal else 0
        if idle > 3 or t > 20000:
            break
        t += 1
    if penalty_mode == "order60":
        loss["penalties"] = ORDER60 * penalty_rate(max_delay)
    return (loss, log) if trace else loss


DUR = [("1h", 1), ("3h", 3), ("6h", 6), ("12h", 12), ("1 day", 24), ("2 days", 48), ("3 days", 72),
       ("5 days", 120), ("7 days", 168), ("14 days", 336), ("21 days", 504), ("28 days", 672)]
ROWS = {
    "Manufacturing": dict(man_down=True),
    "Assembly": dict(asm_down=True),
    "IT system": dict(web_down=True),
    "OT system": dict(man_down=True, asm_down=True),
    "Full disruption (IT+OT)": dict(man_down=True, asm_down=True, web_down=True),
}


def table(mode="delivery"):
    res = {}
    for r, kw in ROWS.items():
        res[r] = {lab: simulate(h, penalty_mode=mode, **kw) for lab, h in DUR}
    return res


def mtpd(kw, threshold, mode="delivery"):
    """first hour at which the total loss of one event exceeds threshold (None = not within 60 days)"""
    lo, hi = 0, 24 * 60
    tot = lambda h: sum(simulate(h, penalty_mode=mode, **kw).values())
    if tot(hi) <= threshold: return None
    while hi - lo > 1:
        mid = (lo + hi) // 2
        lo, hi = (mid, hi) if tot(mid) <= threshold else (lo, mid)
    return hi


if __name__ == "__main__":
    import sys
    mode = sys.argv[1] if len(sys.argv) > 1 else "delivery"
    res = table(mode)
    for r in ROWS:
        print(f"\n== {r}")
        for lab, _ in DUR:
            L = res[r][lab]
            print(f"{lab:>8}: " + "  ".join(f"{k}={v/1e6:7.3f}" for k, v in L.items()) + f"  TOTAL={sum(L.values())/1e6:7.3f} M")
        print("   >13M at h:", mtpd(ROWS[r], 13e6, mode), "  >26M at h:", mtpd(ROWS[r], 26e6, mode))
