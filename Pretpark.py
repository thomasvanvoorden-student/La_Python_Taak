from datetime import date, timedelta


class Ticket:
    def __init__(self, nummer, soort, beurten=0, eigenaar=None):
        self.nummer = nummer
        self.soort = soort
        self.beurten = beurten
        self.gebruik = 0
        self.eigenaar = eigenaar
        self.aankoopdatum = date.today()
        self.bezoekers = {}


class Pretpark:
    def __init__(self, naam):
        self.naam = naam
        self.tickets = {}
        self.aanwezigen = {}

    def verkoop_ticket(self, nummer, soort, beurten=0, eigenaar=None):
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

        self.tickets[nummer] = Ticket(
            nummer, soort, beurten, eigenaar
        )
        print("Ticket", nummer, "verkocht.")

    def binnenkomen(self, nummer, persoon):
        if nummer not in self.tickets:
            print("Ticket bestaat niet.")
            return

        if persoon in self.aanwezigen:
            print(persoon, "is al binnen.")
            return

        ticket = self.tickets[nummer]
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

    def buitengaan(self, persoon):
        if persoon in self.aanwezigen:
            del self.aanwezigen[persoon]
            print(persoon, "verlaat het park.")
        else:
            print(persoon, "is niet in het park.")

    def aantal_bezoekers(self):
        print("Aantal bezoekers:", len(self.aanwezigen))

    def ticket_info(self, nummer):
        if nummer not in self.tickets:
            print("Ticket bestaat niet.")
            return

        ticket = self.tickets[nummer]

        print("\nTicketnummer:", ticket.nummer)
        print("Soort:", ticket.soort)
        print("Aantal keer gebruikt:", ticket.gebruik)

        if ticket.soort == "multipass":
            print("Resterende beurten:",
                  ticket.beurten - ticket.gebruik)