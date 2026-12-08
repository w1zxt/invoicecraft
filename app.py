import argparse, json, html
from decimal import Decimal
from pathlib import Path

def render(data):
    rows=[]
    total=Decimal(0)
    for item in data["items"]:
        q=Decimal(str(item["quantity"]))
        p=Decimal(str(item["price"]))
        if not q.is_finite() or not p.is_finite() or q<=0 or p<0:
            raise ValueError("Invalid quantity or price")
        amount=(q*p).quantize(Decimal("0.01"))
        total+=amount
        rows.append(f"<tr><td>{html.escape(str(item['name']))}</td><td>{q}</td><td>{p:.2f}</td><td>{amount:.2f}</td></tr>")
    client=html.escape(str(data["client"]))
    currency=html.escape(str(data.get("currency","RUB")))
    return f'<!doctype html><meta charset="utf-8"><title>Quote</title><style>body{{font:16px system-ui;max-width:800px;margin:40px auto}}table{{width:100%;border-collapse:collapse}}td,th{{padding:12px;border-bottom:1px solid #ccc;text-align:left}}</style><h1>Quote</h1><p>Client: {client}</p><table><tr><th>Item</th><th>Qty</th><th>Unit price</th><th>Total</th></tr>{"".join(rows)}</table><h2>Total: {total:.2f} {currency}</h2><p>Estimate only, not a tax invoice.</p>'

def main():
    p=argparse.ArgumentParser()
    p.add_argument("input",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    with a.output.open("x",encoding="utf-8") as f:
        f.write(render(json.loads(a.input.read_text(encoding="utf-8"))))
if __name__=="__main__": main()
