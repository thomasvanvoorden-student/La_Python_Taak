from datetime import date, timedelta
from Pretpark import Pretpark


def main() -> None:
    park = Pretpark("Plopsaland")

    vandaag: date = date.today()
    morgen: date = vandaag + timedelta(days=1)

    print("\n--- Tickets verkopen ---")

    park.verkoop_ticket(1, "dagticket")
    park.verkoop_ticket(2, "jaarpas", eigenaar="Emma")
    park.verkoop_ticket(3, "multipass", 3)

    print("\n--- Ongeldige tickets testen ---")

    park.verkoop_ticket(4, "jaarpas", eigenaar="")
    park.verkoop_ticket(5, "jaarpas", eigenaar="   ")
    park.verkoop_ticket(6, "multipass", 0)

    print("\n--- Dagticket met extra beurten ---")

    park.verkoop_ticket(7, "dagticket", 10)
    park.ticket_info(7)

    print("\n--- Bezoekers komen binnen ---")

    park.binnenkomen(1, "Jan")
    park.binnenkomen(2, "Emma")
    park.binnenkomen(3, "Tom")

    park.aantal_bezoekers()

    print("\n--- Tom gaat buiten ---")

    park.buitengaan(3, "Tom")
    park.aantal_bezoekers()

    print("\n--- Tom komt dezelfde dag opnieuw binnen ---")

    park.binnenkomen(3, "Tom", datum=vandaag)

    # Geen extra beurt
    park.ticket_info(3)

    print("\n--- Tom gaat opnieuw buiten ---")

    park.buitengaan(3, "Tom")

    print("\n--- Tom komt de volgende dag binnen ---")

    park.binnenkomen(3, "Tom", datum=morgen)

    # Wel een extra beurt
    park.ticket_info(3)

    print("\n--- Multipass raakt op ---")

    park.binnenkomen(3, "Lisa", datum=morgen)

    # Nu zijn alle 3 beurten gebruikt
    park.ticket_info(3)

    print("\n--- Multipass zonder beurten testen ---")

    park.binnenkomen(3, "Pieter", datum=morgen)

    print("\n--- Jaarpas met verkeerde eigenaar ---")

    park.binnenkomen(2, "Jan")

    print("\n--- Jaarpas na 365 dagen ---")

    park.buitengaan(2, "Emma")

    jaar_later: date = vandaag + timedelta(days=365)

    park.binnenkomen(2, "Emma", datum=jaar_later)

    print("\n--- Dagticket opnieuw gebruiken ---")

    park.buitengaan(1, "Jan")
    park.binnenkomen(1, "Jan")

    print("\n--- Test bezoekers met dezelfde naam ---")

    park.verkoop_ticket(8, "multipass", 2)

    park.binnenkomen(8, "Tom")

    # Tom gebruikt nu twee verschillende tickets
    park.aantal_bezoekers()

    print("\n--- Eindresultaat ---")

    park.aantal_bezoekers()
    park.overzicht_tickets()


if __name__ == "__main__":
    main()