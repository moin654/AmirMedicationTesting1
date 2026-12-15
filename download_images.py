# Run this once on your own computer (needs Python): python download_images.py
import urllib.request, os
os.makedirs("images", exist_ok=True)
URLS = {
  "pharmacist-delivery.jpg": "https://lh3.googleusercontent.com/aida/ALJJyrBu5ThQeDAadQ-zZyHY_z6bVU9C_O2kkpDztbty0MniRaKYPQg1t4Ds732LQohtOnaur_P6FuC3S7c6aOwT-EV4NhOe8xGkhm-ePeZyE47He_Bebwj7QQ7hohzCenFylXo-vLlpE7DF2AmlZsL5cjnqgKzFAEGIBrGOp9FJ8Y4kSpabKzPVa_stRGmRlefPsbU8fs1iaj-JjkrUs_gmWgKv213xpuUoHgJIUemMlGMSN_FcHM4S-ZncPIPb0N8VnGlWgNo",
  "pharmacy-counter.jpg": "https://lh3.googleusercontent.com/aida/ALJJyrDr92dHr2Ns3jOXB1JTLOJazn-b9rw92gd_4vW-pyZ2_Ynp0ha0WCptRIvEE4aaW3f1XdUPSR47P0OsKyd_ALinvBPcKJB-H53T4BzfM1Epv2vYQ8WMmmWu7A02u6LqSDgaRr1EAq4vcJByz0pU6mr8TW8AbTeCHgMM_KhZVeECX0lZCeRgyJsleZKplqZGP4CacKWzHWLl__64sFjKin7muG00eX3VoT-vevIl6n6MjlcKAvvvs1atSpDatyw",
  "pill-organizer.jpg": "https://lh3.googleusercontent.com/aida/ALJJyrAySDwtWWMP6ujbX61k_QO8e6-DBLi5fgVuC5SqoVN0v_RDpWZAksBYBXe66TBGQPZWWbgJTHcSd12bSJGT4SQlWdhdikmBOeYtYV-50GY06_AXnwta1kJEe5m8YEQY7rYnGDKDmm6riUfW4sok-ssDjv_T2ksOzlL7teYdOUBbYwPYzkeUbzoBFJ0CfRmmsUxnK-Jjy9HZwZNYos612CGSU2-hc5sUKb6D7keTWYnw8TQsgcxhByCdqb-wIg",
  "family-support.jpg": "https://lh3.googleusercontent.com/aida/ALJJyrBz9Q6ETjcSo7IfFG84L6DvPNK54ELWnXDNAadjWfV6Knfn_4pq-ZVue4PDoquvHanYebofv-hUqIJmQhpb0uZUEXObgLncFYVDZCepmjXaISWmBPNt-2lNqsYAYyVrfubOHyLQqelJzoA-Erc9MXyggSh0ubMZl49QORHWPwjH3aDHbChYzAfNK22nUSD4uGr783N4SXm3UM_C2WEKL7PlIlu9rBEbOWwopSOaebSV6gY_vF0ma9A2fobK4VsizA"
}
for name, url in URLS.items():
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        open(os.path.join("images", name), "wb").write(urllib.request.urlopen(req, timeout=30).read())
        print("saved", name)
    except Exception as e:
        print("FAILED", name, e)
