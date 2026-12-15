from Pretpark import Pretpark

#test voor git
def main() -> None:
    park = Pretpark("Plopsaland")

    # Tickets verkopen
    park.verkoop_ticket(1, "dagticket")
    park.verkoop_ticket(2, "jaarpas", eigenaar="Emma")
    park.verkoop_ticket(3, "multipass", 10)

    print("\n--- Bezoekers komen binnen ---")

    park.binnenkomen(1, "Jan")
    park.binnenkomen(2, "Emma")
    park.binnenkomen(3, "Tom")
    park.binnenkomen(3, "Lisa")

    park.aantal_bezoekers()

    print("\n--- Tom gaat buiten ---")

    park.buitengaan("Tom")
    park.aantal_bezoekers()

    print("\n--- Tom komt opnieuw binnen ---")

    park.binnenkomen(3, "Tom")

    # Tom gebruikt geen extra beurt
    park.ticket_info(3)

    print("\n--- Jan probeert opnieuw binnen te komen ---")

    park.buitengaan("Jan")
    park.binnenkomen(1, "Jan")

    print("\n--- Emma gaat buiten en komt terug ---")

    park.buitengaan("Emma")
    park.binnenkomen(2, "Emma")

    print("\n--- Nieuwe vriend komt binnen ---")

    park.binnenkomen(3, "Pieter")

    print("\n--- Eindresultaat ---")

    park.aantal_bezoekers()

    park.ticket_info(1)
    park.ticket_info(2)
    park.ticket_info(3)


if __name__ == "__main__":
    main()