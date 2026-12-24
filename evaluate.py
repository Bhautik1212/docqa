from app.rag import Index
cases = [("Can I get refunds after purchase?", "refunds.md"),
         ("How long does standard shipping take?", "shipping.md"),
         ("Is international shipping offered?", "shipping.md"),
         ("Who is the chief executive?", None)]
index = Index()
passed = 0
for q, want in cases:
    hits = index.search(q)
    got = hits[0]["source"] if hits else None
    passed += got == want
    print(f"{'PASS' if got == want else 'FAIL'}  {q} -> {got}")
print(f"{passed}/{len(cases)} passed")
