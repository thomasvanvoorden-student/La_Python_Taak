from datetime import date, timedelta


class Ticket:
    nummer: int
    soort: str
    beurten: int
    gebruik: int
    eigenaar: str | None
    aankoopdatum: date
    bezoekers: dict[str, set[date]]

    def __init__(
        self,
        nummer: int,
        soort: str,
        beurten: int = 0,
        eigenaar: str | None = None
    ) -> None:
        self.nummer = nummer
        self.soort = soort
        self.beurten = beurten
        self.gebruik = 0
        self.eigenaar = eigenaar
        self.aankoopdatum = date.today()
        self.bezoekers = {}


class Pretpark:
    naam: str
    tickets: dict[int, Ticket]
    aanwezigen: dict[tuple[str, int], date]

    def __init__(self, naam: str) -> None:
        self.naam = naam
        self.tickets = {}
        self.aanwezigen = {}

    def verkoop_ticket(
        self,
        nummer: int,
        soort: str,
        beurten: int = 0,
        eigenaar: str | None = None
    ) -> None:

        if nummer in self.tickets:
            print("Dit ticket bestaat al.")
            return

        if soort not in ["dagticket", "jaarpas", "multipass"]:
            print("Ongeldig tickettype.")
            return

        if soort == "dagticket":
            beurten = 1

        if soort == "multipass" and beurten <= 0:
            print("Een multipass moet minstens 1 beurt hebben.")
            return

        if soort == "jaarpas":
            if eigenaar is None or eigenaar.strip() == "":
                print("Een jaarpas moet een geldige eigenaar hebben.")
                return

        ticket = Ticket(nummer, soort, beurten, eigenaar)
        self.tickets[nummer] = ticket

        print("Ticket", nummer, "verkocht.")

    def zoek_ticket(self, nummer: int) -> Ticket | None:
        return self.tickets.get(nummer)

    def binnenkomen(
        self,
        nummer: int,
        persoon: str,
        datum: date | None = None
    ) -> None:

        if datum is None:
            datum = date.today()

        ticket: Ticket | None = self.zoek_ticket(nummer)

        if ticket is None:
            print("Ticket bestaat niet.")
            return

        sleutel = (persoon, nummer)

        if sleutel in self.aanwezigen:
            print(persoon, "is al binnen met ticket", nummer)
            return

        if ticket.soort == "dagticket":

            if ticket.gebruik >= 1:
                print("Dagticket is al gebruikt.")
                return

            ticket.gebruik += 1

        elif ticket.soort == "jaarpas":

            if ticket.eigenaar is None:
                print("Deze jaarpas heeft geen eigenaar.")
                return

            if persoon != ticket.eigenaar:
                print("Deze jaarpas is niet van", persoon)
                return

            if datum >= ticket.aankoopdatum + timedelta(days=365):
                print("Jaarpas is verlopen.")
                return

            ticket.gebruik += 1

        elif ticket.soort == "multipass":

            bezochte_dagen = ticket.bezoekers.get(persoon, set())

            if datum not in bezochte_dagen:

                if ticket.gebruik >= ticket.beurten:
                    print("Geen beurten meer beschikbaar.")
                    return

                ticket.gebruik += 1

                if persoon not in ticket.bezoekers:
                    ticket.bezoekers[persoon] = set()

                ticket.bezoekers[persoon].add(datum)

        self.aanwezigen[sleutel] = datum
        print(persoon, "komt binnen.")

    def buitengaan(self, nummer: int, persoon: str) -> None:

        sleutel = (persoon, nummer)

        if sleutel in self.aanwezigen:
            del self.aanwezigen[sleutel]
            print(persoon, "verlaat het park.")
        else:
            print(persoon, "is niet in het park met ticket", nummer)

    def aantal_bezoekers(self) -> int:

        aantal = len(self.aanwezigen)
        print("Aantal bezoekers:", aantal)
        return aantal

    def ticket_info(self, nummer: int) -> None:

        ticket: Ticket | None = self.zoek_ticket(nummer)

        if ticket is None:
            print("Ticket bestaat niet.")
            return

        print("\nTicketnummer:", ticket.nummer)
        print("Soort:", ticket.soort)
        print("Aantal keer gebruikt:", ticket.gebruik)

        if ticket.soort == "multipass":
            print(
                "Resterende beurten:",
                ticket.beurten - ticket.gebruik
            )

    def overzicht_tickets(self) -> None:

        print("\n--- Overzicht van alle tickets ---")

        if not self.tickets:
            print("Er zijn nog geen tickets verkocht.")
            return

        for ticket in self.tickets.values():

            print("\nTicketnummer:", ticket.nummer)
            print("Soort:", ticket.soort)
            print("Aantal keer gebruikt:", ticket.gebruik)

            if ticket.soort == "multipass":
                print(
                    "Resterende beurten:",
                    ticket.beurten - ticket.gebruik
                )