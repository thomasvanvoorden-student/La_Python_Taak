from datetime import date, timedelta


class Ticket:
    nummer: int
    soort: str
    beurten: int
    gebruik: int
    eigenaar: str | None
    aankoopdatum: date
    bezoekers: dict[str, date]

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
    aanwezigen: dict[str, int]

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

        if soort == "multipass" and beurten <= 0:
            print("Een multipass moet minstens 1 beurt hebben.")
            return

        if soort == "jaarpas" and eigenaar is None:
            print("Een jaarpas moet een eigenaar hebben.")
            return

        ticket = Ticket(nummer, soort, beurten, eigenaar)
        self.tickets[nummer] = ticket

        print("Ticket", nummer, "verkocht.")

    def zoek_ticket(self, nummer: int) -> Ticket | None:
        return self.tickets.get(nummer)

    def binnenkomen(self, nummer: int, persoon: str) -> None:
        ticket: Ticket | None = self.zoek_ticket(nummer)

        if ticket is None:
            print("Ticket bestaat niet.")
            return

        if persoon in self.aanwezigen:
            print(persoon, "is al binnen.")
            return

        vandaag = date.today()

        if ticket.soort == "dagticket":
            if ticket.gebruik >= 1:
                print("Dagticket is al gebruikt.")
                return

            ticket.gebruik += 1

        elif ticket.soort == "jaarpas":
            if persoon != ticket.eigenaar:
                print("Deze jaarpas is niet van", persoon)
                return

            if vandaag >= ticket.aankoopdatum + timedelta(days=365):
                print("Jaarpas is verlopen.")
                return

            ticket.gebruik += 1

        elif ticket.soort == "multipass":
            if ticket.bezoekers.get(persoon) != vandaag:
                if ticket.gebruik >= ticket.beurten:
                    print("Geen beurten meer beschikbaar.")
                    return

                ticket.gebruik += 1
                ticket.bezoekers[persoon] = vandaag

        self.aanwezigen[persoon] = nummer
        print(persoon, "komt binnen.")

    def buitengaan(self, persoon: str) -> None:
        if persoon in self.aanwezigen:
            del self.aanwezigen[persoon]
            print(persoon, "verlaat het park.")
        else:
            print(persoon, "is niet in het park.")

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
