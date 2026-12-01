"""Builds BIA_carware_slide20.xlsx from the hourly simulation in bia_sim.py."""
from openpyxl import Workbook
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter as L
import bia_sim as S

GRN, YEL, RED_ = (PatternFill('solid', fgColor=c) for c in ('92D050', 'FFFF00', 'FF0000'))
HDR = PatternFill('solid', fgColor='1F3864'); GREY = PatternFill('solid', fgColor='D9D9D9')
HF = Font(bold=True, color='FFFFFF'); B = Font(bold=True)
thin = Side(style='thin', color='999999'); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
WR = Alignment(wrap_text=True, vertical='center')

wb = Workbook()


def bia_sheet(ws, mode, title):
    res = S.table(mode)
    ws['A1'] = title; ws['A1'].font = Font(bold=True, size=13)
    ws['A2'] = "Direct financial impact of ONE disruption of the activity (EUR). Values from the hourly simulation bia_sim.py; TOTAL rows are live sums."
    # severity scale (case Table 4 / slide 20)
    sc = [("0", "No impact", "Loss = 0", None), ("1", "Low", "0 < loss <= 13 MEUR", GRN),
          ("2", "Medium", "13 < loss <= 26 MEUR", YEL), ("3", "High", "loss > 26 MEUR", RED_)]
    for i, (a, b, c, f) in enumerate(sc):
        for j, v in enumerate((a, b, c)):
            cell = ws.cell(3 + i, 1 + j, v); cell.border = BOX
            if f and j == 1: cell.fill = f
    r0 = 8
    heads = ["Carware's activity", "Impact type"] + [d for d, _ in S.DUR] + ["MTPD (loss > 26 MEUR)", "Medium from (> 13 MEUR)"]
    for j, h in enumerate(heads, 1):
        c = ws.cell(r0, j, h); c.fill = HDR; c.font = HF; c.alignment = WR; c.border = BOX
    rows = [("Manufacturing", [("Non-delivery", ["nondelivery"]), ("Contractual penalties", ["penalties"]),
                               ("Production recovery", ["recovery_man", "recovery_asm"])], True),
            ("Assembly", [("Non-delivery", ["nondelivery"]), ("Contractual penalties", ["penalties"]),
                          ("Production recovery", ["recovery_man", "recovery_asm"])], True),
            ("IT system", [("Online sales", ["missed_online", "nondelivery", "penalties", "recovery_man", "recovery_asm"])], False),
            ("OT system", [("Manufacturing & Assembly", None)], False),
            ("Full disruption (IT+OT)", [("All categories", None)], False)]
    r = r0 + 1
    total_cells = []
    for name, items, with_total in rows:
        start = r
        for lab, keys in items:
            ws.cell(r, 2, lab).border = BOX
            for j, (d, _) in enumerate(S.DUR):
                Lr = res[name][d]
                v = sum(Lr.values()) if keys is None else sum(Lr[k] for k in keys)
                c = ws.cell(r, 3 + j, round(v)); c.number_format = '#,##0'; c.border = BOX
                if not with_total: total_cells.append(c.coordinate)
            r += 1
        if with_total:
            ws.cell(r, 2, "TOTAL").font = B; ws.cell(r, 2).fill = GREY; ws.cell(r, 2).border = BOX
            for j in range(len(S.DUR)):
                col = L(3 + j)
                c = ws.cell(r, 3 + j, f"=SUM({col}{start}:{col}{r-1})"); c.number_format = '#,##0'; c.font = B; c.border = BOX
                total_cells.append(c.coordinate)
            r += 1
        ws.cell(start, 1, name).font = B
        ws.merge_cells(start_row=start, start_column=1, end_row=r - 1, end_column=1)
        ws.cell(start, 1).alignment = WR
        kw = S.ROWS[name]
        for k, thr in ((0, 26e6), (1, 13e6)):
            h = S.mtpd(kw, thr, mode)
            txt = f"> 60 days (only online sales lost: {26e6/12500/24:.0f} d)" if (h is None and thr == 26e6 and name == 'IT system') else ("> 60 days" if h is None else f"{h} h = {h/24:.1f} days")
            c = ws.cell(start, 3 + len(S.DUR) + k, txt); c.alignment = WR; c.border = BOX
            if k == 0: c.font = B
            ws.merge_cells(start_row=start, start_column=3 + len(S.DUR) + k, end_row=r - 1, end_column=3 + len(S.DUR) + k)
    for coord in total_cells:
        ws.conditional_formatting.add(coord, CellIsRule(operator='greaterThan', formula=['26000000'], fill=RED_))
        ws.conditional_formatting.add(coord, CellIsRule(operator='between', formula=['13000000.01', '26000000'], fill=YEL))
        ws.conditional_formatting.add(coord, CellIsRule(operator='between', formula=['0.01', '13000000'], fill=GRN))
    ws.column_dimensions['A'].width = 22; ws.column_dimensions['B'].width = 24
    for j in range(len(S.DUR)): ws.column_dimensions[L(3 + j)].width = 12
    ws.column_dimensions[L(3 + len(S.DUR))].width = 22; ws.column_dimensions[L(4 + len(S.DUR))].width = 20
    ws.row_dimensions[r0].height = 32
    ws.cell(r + 1, 1, "Colours apply to TOTAL rows and to single-line rows (severity of the whole event). Columns 21 and 28 days extend the slide's scale, as allowed by the professor.").font = Font(italic=True)
    return r


ws = wb.active; ws.title = 'BIA_slide20'
bia_sheet(ws, "delivery", "Carware BIA - slide 20 (main reading: penalty = % of the value of each late delivery)")
ws2 = wb.create_sheet('BIA_alt_order60')
bia_sheet(ws2, "order60", "SENSITIVITY - penalty = % of the whole 60-day contractual order (36 MEUR), set by the worst delay")

# assumptions
wa = wb.create_sheet('Assumptions')
A = [("Data from the case (Story_Carware_cyber_2026.pdf)", ""),
     ("Order value per hour", "50,000 EUR/h, flat, 24/7 continuous operation (p.4, p.9)"),
     ("Order mix", "50% contractual, 25% offline (phone), 25% online (p.6-7)"),
     ("Contractual penalties", "delay > 2 d: 20%, > 5 d: 50%, > 10 d: 80% of the order value; contractual orders never cancelled (p.6)"),
     ("Online/offline orders", "cancelled if not shipped within 3 days = non-delivery, no penalty (p.6-7)"),
     ("Online orders while the website is down", "cannot be placed and are never recovered = missed sales (p.7)"),
     ("Offline orders", "can be taken from home even during a disruption (p.3)"),
     ("Stocks (current level)", "internal parts 3 d (capacity 6 d), external parts 3 d (cap. 6 d), raw material 5 d (cap. 10 d); no finished-goods stock: ATO, assembled = shipped (p.3, p.5)"),
     ("Production recovery", "manufacturing and assembly up to +20% until the backlog is recovered; +1,000 EUR/h each while above nominal (p.14-15)"),
     ("Priority", "after a disruption the whole capacity first serves contractual backlog, then online/offline (p.15)"),
     ("Severity scale", "Low <= 13 MEUR, Medium <= 26 MEUR, High > 26 MEUR (Table 4, slide 20)"),
     ("", ""),
     ("Our modelling assumptions", ""),
     ("A1", "One disruption at a time; each row = only that activity unavailable for the whole duration (0% capacity), then back to 100%"),
     ("A2", "Cause-independent (lecture 19): no partial RLO, no data loss, no physical damage (integrity loss is excluded by the case, p.9)"),
     ("A3", "Hourly steps like the BCG simulator; delay = shipping hour - order hour"),
     ("A4", "Raw material and external parts are replenished by suppliers/logistics (not disrupted) -> never binding in these rows"),
     ("A5", "Manufacturing keeps the internal-parts stock at its 3-day default; when assembly is down it keeps producing into the spare storage (up to 6 d)"),
     ("A6", "Assembly runs at +20% whenever there is a backlog; manufacturing at +20% whenever the parts stock is below 3 d"),
     ("A7", "Penalty brackets are not cumulative: the delay of each delivery sets one rate (main reading). Alternative: rate x whole 60-day order (sheet BIA_alt_order60)"),
     ("A8", "IT row = online sales only, as in the case table (offline from home, administration not loss-generating); ERP->OT dependency appears in the Full row"),
     ("A9", "OT row = manufacturing + assembly down together; Full row = OT + website down"),
     ("A10", "Losses valued at order value (as the case defines non-delivery and missed sales), not margin")]
for i, (a, b) in enumerate(A, 1):
    wa.cell(i, 1, a).font = B if b == "" or a.startswith("A") and len(a) <= 3 else Font()
    wa.cell(i, 2, b).alignment = WR
wa.column_dimensions['A'].width = 40; wa.column_dimensions['B'].width = 120

# hourly trace example
wt = wb.create_sheet('Trace_Assembly_2d')
_, log = S.simulate(48, asm_down=True, trace=True)
for j, h in enumerate(["hour", "internal parts stock (h)", "contractual backlog (h of demand)", "online+offline backlog (h)", "assembled & shipped", "manufactured"], 1):
    c = wt.cell(1, j, h); c.fill = HDR; c.font = HF; c.alignment = WR
for i, row in enumerate(log, 2):
    for j, v in enumerate(row, 1): wt.cell(i, j, v)
for j in range(1, 7): wt.column_dimensions[L(j)].width = 18
wt.row_dimensions[1].height = 45
wt.cell(1, 8, "Assembly down for 48 h: contractual backlog is served first at +20%, so the oldest online/offline orders exceed 3 days and are cancelled (non-delivery) even though the outage lasted only 2 days.").alignment = WR
wt.column_dimensions['H'].width = 60

wb.save('BIA_carware_slide20.xlsx')
print("ok")
