import random

random.seed(1)
merchants = ["Daraz", "Careem", "Foodpanda", "Imtiaz Store", "Netflix"]
categories = ["shopping", "transport", "food", "Food", "  Transport ", "entertainment"]

with open("data/messy_sample.csv", "w") as f:
    f.write("date,merchant,amount,category\n")
    for i in range(100):
        day = random.randint(1, 28)
        amount = random.choice(["1200", "350.50", '"2,400"', "abc", "", "980", "75.25"])
        f.write(f"2026-11-{day:02d},{random.choice(merchants)},{amount},{random.choice(categories)}\n")