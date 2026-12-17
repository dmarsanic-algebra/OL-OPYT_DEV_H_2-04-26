vozila = {
    1: {
        "tip": "Osobno",
        "proizvodac": "BMW",
        "registracija": "ZG-1234-AB",
        "godina": 2020,
        "cijena": 25000.00,
    },
    2: {
        "tip": "Teretno",
        "proizvodac": "Mercedes",
        "registracija": "ZG-5678-CD",
        "godina": 2022,
        "cijena": 42000.00,
    },
    3: {
        "tip": "Osobno",
        "proizvodac": "Audi",
        "registracija": "ST-4321-EF",
        "godina": 2019,
        "cijena": 19500.50,
    },
    4: {
        "tip": "Kombi",
        "proizvodac": "Ford",
        "registracija": "RI-9876-GH",
        "godina": 2021,
        "cijena": 28000.00,
    },
}

# Naslovni red tablice
print(
    f"{'ID'}\t"
    f"{'Tip':<12}"
    f"{'Proizvođač':<15}"
    f"{'Registracija':<16}"
    f"{'Godina':>8}"
    f"{'Cijena EUR':>15}"
)

print("-" * 74)

# Ispis podataka
for id_vozila, vozilo in vozila.items():

    print(
        f"{id_vozila}\t"
        f"{vozilo['tip']:<12}"
        f"{vozilo['proizvodac']:<15}"
        f"{vozilo['registracija']:<16}"
        f"{vozilo['godina']:>8}"
        f"{vozilo['cijena']:>15.2f}"
    )
