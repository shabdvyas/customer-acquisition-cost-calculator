"""CAC & LTV Calculator — customer acquisition cost vs lifetime value."""
import sys


def cac_ltv(spend, customers, avg_order, orders_per_year, years, churn_pct):
    cac = spend / customers if customers else 0
    ltv = avg_order * orders_per_year * years
    ratio = (ltv / cac) if cac else 0
    return cac, ltv, ratio


def demo():
    cac, ltv, ratio = cac_ltv(60000, 120, 999, 4, 2, 20)
    print("=== CAC & LTV Calculator (demo) ===")
    print(f"Marketing spend: Rs 60,000 for 120 customers")
    print(f"CAC:  Rs {cac:,.0f} per customer")
    print(f"LTV:  Rs {ltv:,.0f} per customer")
    print(f"LTV : CAC ratio = {ratio:.1f} : 1")
    print("Healthy startups aim for LTV:CAC of 3:1 or better.")


def main():
    if "--demo" in sys.argv:
        demo()
        return
    print("=== CAC & LTV Calculator ===")
    spend = float(input("Total marketing/sales spend (Rs): "))
    customers = int(input("New customers acquired: "))
    avg_order = float(input("Average order value (Rs): "))
    orders = float(input("Orders per customer per year: "))
    years = float(input("Average customer lifetime (years): "))
    cac, ltv, ratio = cac_ltv(spend, customers, avg_order, orders, years, 0)
    print(f"\nCAC: Rs {cac:,.2f} per customer")
    print(f"LTV: Rs {ltv:,.2f} per customer")
    print(f"LTV : CAC = {ratio:.2f} : 1")
    if ratio >= 3:
        print("Excellent — each customer is worth 3x+ what they cost to win.")
    elif ratio >= 1:
        print("Sustainable, but try to raise LTV or cut CAC.")
    else:
        print("WARNING: you spend more to win a customer than they ever pay you.")


if __name__ == "__main__":
    main()
